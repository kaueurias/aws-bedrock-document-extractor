import json
import boto3
import base64
import os
from datetime import datetime

bedrock = boto3.client('bedrock-runtime', region_name=os.environ.get('REGION', 'us-east-1'))
dynamodb = boto3.resource('dynamodb')
s3 = boto3.client('s3')

TEMPLATES_TABLE = os.environ.get('TEMPLATES_TABLE')
BUCKET_NAME = os.environ.get('BUCKET_NAME')
MODEL_ID = os.environ.get('MODEL_ID', 'us.anthropic.claude-opus-4-6-v1:0')

def get_template(document_type):
    """Busca template de extração do DynamoDB"""
    table = dynamodb.Table(TEMPLATES_TABLE)
    response = table.get_item(Key={'document_type': document_type})
    return response.get('Item', get_default_template(document_type))

def get_default_template(document_type):
    """Templates padrão para tipos comuns"""
    templates = {
        'boleto': {
            'fields': ['codigo_barras', 'linha_digitavel', 'valor', 'vencimento', 'beneficiario', 'pagador', 'nosso_numero'],
            'validation': {'valor': 'numeric', 'vencimento': 'date'}
        },
        'fatura': {
            'fields': ['numero_fatura', 'cnpj_emissor', 'razao_social', 'valor_total', 'data_emissao', 'data_vencimento', 'itens'],
            'validation': {'valor_total': 'numeric', 'cnpj_emissor': 'cnpj'}
        },
        'guia_imposto': {
            'fields': ['tipo_guia', 'codigo_barras', 'valor', 'vencimento', 'contribuinte', 'cpf_cnpj', 'periodo_apuracao'],
            'validation': {'valor': 'numeric', 'vencimento': 'date'}
        }
    }
    return templates.get(document_type, {'fields': [], 'validation': {}})

def build_prompt(document_type, template):
    """Constrói prompt dinâmico baseado no template"""
    fields_str = ', '.join([f'"{field}"' for field in template['fields']])
    
    validation_rules = []
    for field, rule in template.get('validation', {}).items():
        if rule == 'numeric':
            validation_rules.append(f'- {field}: deve ser numérico')
        elif rule == 'date':
            validation_rules.append(f'- {field}: formato DD/MM/AAAA')
        elif rule == 'cnpj':
            validation_rules.append(f'- {field}: formato XX.XXX.XXX/XXXX-XX')
    
    validation_str = '\n'.join(validation_rules) if validation_rules else 'Nenhuma validação específica'
    
    prompt = f"""Você é um assistente especializado em extração de dados de documentos do tipo: {document_type.upper()}.

Analise o documento e extraia as seguintes informações:

CAMPOS OBRIGATÓRIOS: {fields_str}

REGRAS DE VALIDAÇÃO:
{validation_str}

IMPORTANTE: 
- Retorne APENAS um objeto JSON válido
- Sem texto adicional, sem markdown, sem explicações
- Se um campo não for encontrado, use null
- Mantenha formatação original dos valores quando possível

Estrutura do JSON:
{{
  {', '.join([f'"{field}": "valor ou null"' for field in template['fields']])}
}}

Retorne APENAS o JSON."""
    
    return prompt

def extract_data(pdf_bytes, document_type):
    """Extrai dados do PDF usando Bedrock"""
    template = get_template(document_type)
    prompt = build_prompt(document_type, template)
    
    if isinstance(pdf_bytes, str):
        pdf_bytes = pdf_bytes.encode('latin-1')
    
    message = {
        "role": "user",
        "content": [
            {
                "document": {
                    "format": "pdf",
                    "name": "documento",
                    "source": {"bytes": pdf_bytes}
                }
            },
            {"text": prompt}
        ]
    }
    
    response = bedrock.converse(
        modelId=MODEL_ID,
        messages=[message],
        inferenceConfig={"maxTokens": 3000, "temperature": 0}
    )
    
    response_text = response['output']['message']['content'][0]['text']
    cleaned = response_text.strip()
    if cleaned.startswith('```'):
        lines = cleaned.split('\n')
        cleaned = '\n'.join(lines[1:-1]) if len(lines) > 2 else cleaned
    
    return json.loads(cleaned)

def get_upload_url(document_type, filename):
    """Gera presigned URL para upload direto no S3"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    s3_key = f"uploads/{document_type}/{timestamp}_{filename}"
    
    presigned_url = s3.generate_presigned_url(
        'put_object',
        Params={'Bucket': BUCKET_NAME, 'Key': s3_key, 'ContentType': 'application/pdf'},
        ExpiresIn=300
    )
    
    return {'upload_url': presigned_url, 's3_key': s3_key}

def process_from_s3(s3_key, document_type):
    """Processa PDF já armazenado no S3"""
    print(f"Reading from S3: {s3_key}")
    obj = s3.get_object(Bucket=BUCKET_NAME, Key=s3_key)
    pdf_bytes = obj['Body'].read()
    print(f"PDF size: {len(pdf_bytes)} bytes")
    print(f"PDF header: {pdf_bytes[:10]}")
    
    if not pdf_bytes.startswith(b'%PDF'):
        raise ValueError(f"Invalid PDF format. Header: {pdf_bytes[:10]}")
    
    extracted_data = extract_data(pdf_bytes, document_type)
    
    timestamp = datetime.now().isoformat()
    result_key = f"processed/{document_type}/{timestamp}.json"
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=result_key,
        Body=json.dumps(extracted_data),
        ContentType='application/json'
    )
    
    extracted_data['s3_location'] = f"s3://{BUCKET_NAME}/{result_key}"
    return extracted_data

def lambda_handler(event, context):
    """Handler principal da Lambda"""
    try:
        method = event.get('requestContext', {}).get('http', {}).get('method', event.get('httpMethod', ''))
        
        if method == 'OPTIONS':
            return {
                'statusCode': 200,
                'headers': {
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': 'POST, OPTIONS',
                    'Access-Control-Allow-Headers': '*'
                },
                'body': ''
            }
        
        body = event.get('body', '')
        pdf_bytes = base64.b64decode(body)
        
        if not pdf_bytes.startswith(b'%PDF'):
            raise ValueError("Invalid PDF")
        
        document_type = event.get('queryStringParameters', {}).get('type', 'boleto')
        extracted_data = extract_data(pdf_bytes, document_type)
        
        if BUCKET_NAME:
            timestamp = datetime.now().isoformat()
            s3_key = f"processed/{document_type}/{timestamp}.json"
            s3.put_object(Bucket=BUCKET_NAME, Key=s3_key, Body=json.dumps(extracted_data), ContentType='application/json')
            extracted_data['s3_location'] = f"s3://{BUCKET_NAME}/{s3_key}"
        
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'success': True, 'document_type': document_type, 'data': extracted_data})
        }
    
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'success': False, 'error': str(e)})
        }
