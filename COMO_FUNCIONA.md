# Como Funciona - Passo a Passo

## Visão Geral Simples

Você faz o deploy uma vez, e depois pode processar qualquer tipo de documento via API ou interface web, sem precisar mexer em código.

## Fluxo Completo

```
1. VOCÊ                    2. API GATEWAY           3. LAMBDA                4. BEDROCK
   │                           │                        │                        │
   │ POST /extract?type=boleto │                        │                        │
   │ + arquivo PDF             │                        │                        │
   ├──────────────────────────>│                        │                        │
   │                           │ Invoca Lambda          │                        │
   │                           ├───────────────────────>│                        │
   │                           │                        │ Busca template         │
   │                           │                        │ no DynamoDB            │
   │                           │                        │ (tipo: boleto)         │
   │                           │                        │                        │
   │                           │                        │ Constrói prompt:       │
   │                           │                        │ "Extraia: codigo_barras│
   │                           │                        │  valor, vencimento..." │
   │                           │                        │                        │
   │                           │                        │ Envia PDF + prompt     │
   │                           │                        ├───────────────────────>│
   │                           │                        │                        │
   │                           │                        │                        │ Analisa PDF
   │                           │                        │                        │ Extrai dados
   │                           │                        │                        │
   │                           │                        │ Retorna JSON           │
   │                           │                        │<───────────────────────┤
   │                           │                        │                        │
   │                           │                        │ Salva no S3            │
   │                           │                        │ (opcional)             │
   │                           │                        │                        │
   │                           │ Retorna resultado      │                        │
   │                           │<───────────────────────┤                        │
   │ JSON com dados extraídos  │                        │                        │
   │<──────────────────────────┤                        │                        │
   │                           │                        │                        │
```

## Exemplo Prático

### 1. Deploy (Primeira vez - 3 minutos)

```bash
cd generic-doc-extractor
scripts\deploy.bat
```

**O que acontece:**
- Terraform cria todos os recursos AWS
- Lambda é empacotada e enviada
- API Gateway é configurada
- DynamoDB é criada com templates padrão
- S3 bucket é criado

**Resultado:**
```
✅ Deploy concluído!
API URL: https://abc123.execute-api.us-east-1.amazonaws.com
```

### 2. Processar um Boleto

**Opção A - Via cURL:**
```bash
curl -X POST https://abc123.execute-api.us-east-1.amazonaws.com/extract?type=boleto \
  -H "Content-Type: application/pdf" \
  --data-binary @meu_boleto.pdf
```

**Opção B - Via Interface Web:**
1. Abra `web/index.html` no navegador
2. Cole a URL da API no código
3. Selecione "Boleto"
4. Faça upload do PDF
5. Clique em "Extrair Dados"

**Opção C - Via Python:**
```python
python examples/test_api.py \
  https://abc123.execute-api.us-east-1.amazonaws.com \
  meu_boleto.pdf \
  boleto
```

### 3. Resposta que Você Recebe

```json
{
  "success": true,
  "document_type": "boleto",
  "data": {
    "codigo_barras": "34191.79001 01043.510047 91020.150008 1 96610000050000",
    "linha_digitavel": "34191790010104351004791020150008196610000050000",
    "valor": "500.00",
    "vencimento": "15/03/2024",
    "beneficiario": "Banco XYZ",
    "cnpj_beneficiario": "12.345.678/0001-90",
    "pagador": "João da Silva",
    "cpf_cnpj_pagador": "123.456.789-00",
    "nosso_numero": "12345678",
    "numero_documento": "DOC-001"
  },
  "s3_location": "s3://doc-extractor-xyz/processed/boleto/2024-02-17T10:30:00.json"
}
```

## Como Adicionar Novos Tipos de Documentos

### Cenário: Você quer processar "Recibos de Aluguel"

**Passo 1 - Defina os campos:**
```python
# examples/configure_template.py
configure_template(
    table_name='doc-extractor-templates',
    document_type='recibo_aluguel',
    fields=[
        'numero_recibo',
        'mes_referencia',
        'valor_aluguel',
        'valor_condominio',
        'valor_iptu',
        'valor_total',
        'locador',
        'locatario',
        'endereco_imovel',
        'data_pagamento'
    ],
    validation_rules={
        'valor_total': 'numeric',
        'data_pagamento': 'date'
    }
)
```

**Passo 2 - Execute:**
```bash
python examples/configure_template.py
```

**Passo 3 - Use:**
```bash
curl -X POST https://[API_URL]/extract?type=recibo_aluguel \
  --data-binary @recibo.pdf
```

**Pronto!** Não precisa mexer em código, fazer redeploy, nada. O template já está disponível.

## Como Funciona Internamente

### 1. Lambda Recebe a Requisição
```python
# lambda/handler.py
def lambda_handler(event, context):
    # Extrai PDF do body
    pdf_bytes = base64.b64decode(event['body'])
    
    # Extrai tipo do documento da query string
    document_type = event['queryStringParameters']['type']  # Ex: "boleto"
```

### 2. Busca Template no DynamoDB
```python
# Busca configuração do tipo de documento
template = dynamodb.get_item(
    Key={'document_type': 'boleto'}
)

# Retorna algo como:
{
    'fields': ['codigo_barras', 'valor', 'vencimento', ...],
    'validation': {'valor': 'numeric', 'vencimento': 'date'}
}
```

### 3. Constrói Prompt Dinâmico
```python
prompt = f"""
Você é especialista em extração de dados de: BOLETO

Extraia os seguintes campos:
- codigo_barras
- valor (deve ser numérico)
- vencimento (formato DD/MM/AAAA)
- beneficiario
...

Retorne APENAS JSON válido.
"""
```

### 4. Envia para Bedrock
```python
response = bedrock.converse(
    modelId='us.anthropic.claude-opus-4-6-v1',
    messages=[{
        'role': 'user',
        'content': [
            {'document': {'format': 'pdf', 'source': {'bytes': pdf_bytes}}},
            {'text': prompt}
        ]
    }]
)
```

### 5. Parseia e Retorna
```python
# Bedrock retorna texto JSON
json_text = response['output']['message']['content'][0]['text']

# Parseia para objeto Python
data = json.loads(json_text)

# Salva no S3 (opcional)
s3.put_object(
    Bucket='doc-extractor-xyz',
    Key=f'processed/boleto/{timestamp}.json',
    Body=json.dumps(data)
)

# Retorna para o cliente
return {
    'statusCode': 200,
    'body': json.dumps({
        'success': True,
        'document_type': 'boleto',
        'data': data
    })
}
```

## Parametrização - O Diferencial

### Sua Demo Atual (Hardcoded)
```python
# app.py - linha 20
SYSTEM_PROMPT = """
Extraia: cnpj_fornecedor, cnpj_tenda, valor_total...
"""
# ❌ Para mudar, precisa editar código e reiniciar
```

### Nova Solução (Parametrizada)
```python
# lambda/handler.py
template = get_template(document_type)  # Busca do DynamoDB
prompt = build_prompt(document_type, template)  # Constrói dinamicamente
# ✅ Para mudar, só atualiza DynamoDB (sem código, sem redeploy)
```

## Tipos Pré-Configurados

A solução já vem com 7 tipos prontos:

1. **boleto** - Boletos bancários
2. **fatura** - Faturas comerciais
3. **identidade** - RG, CNH, Passaporte
4. **certidao_imovel** - Certidões de matrícula
5. **contrato** - Contratos em geral
6. **nota_fiscal** - NF-e
7. **guia_imposto** - DARF, GPS, GARE

Você pode usar qualquer um imediatamente após o deploy.

## Integração com Sua Demo Atual

### Manter Lógica FB60/SAP

```python
# Configure template específico para FB60
configure_template(
    document_type='fb60_sap',
    fields=[
        'cnpj_fornecedor',
        'cnpj_tenda',  # Apenas 8 dígitos
        'razao_social_fornecedor',
        'valor_total',
        'dados_bancarios',
        'tipo_documento_sap',
        'forma_pagamento',
        'data_vencimento',
        'codigo_barras_linha_digitavel',
        'numero_documento'
    ],
    validation_rules={
        'cnpj_fornecedor': 'cnpj',
        'cnpj_tenda': 'cnpj_8_digits',  # Customizado
        'valor_total': 'numeric',
        'data_vencimento': 'date'
    }
)
```

Depois use:
```bash
curl -X POST https://[API_URL]/extract?type=fb60_sap \
  --data-binary @documento_tenda.pdf
```

## Vantagens vs Demo Atual

| Aspecto | Demo Atual | Nova Solução |
|---------|------------|--------------|
| **Infraestrutura** | Streamlit local | AWS Serverless |
| **Escalabilidade** | 1 usuário | Milhares simultâneos |
| **Tipos de docs** | 1 (FB60) | 7+ (extensível) |
| **Mudanças** | Editar código | Atualizar DynamoDB |
| **Deploy** | Manual | 3 minutos (Terraform) |
| **Custo** | Servidor 24/7 | Pay-per-use (~$5/mês) |
| **Acesso** | Local | API REST (qualquer lugar) |
| **Interface** | Streamlit | API + Web UI opcional |

## Próximos Passos

1. **Teste o deploy:**
   ```bash
   cd generic-doc-extractor
   scripts\deploy.bat
   ```

2. **Processe um documento de teste:**
   ```bash
   python examples/test_api.py [API_URL] ../docs/1900165025\ -\ FATURA.pdf fatura
   ```

3. **Configure template FB60 se necessário:**
   ```bash
   python examples/configure_template.py
   ```

4. **Integre com sua aplicação atual** (Streamlit, web app, etc)

## Dúvidas Comuns

**P: Preciso redeployar para adicionar novo tipo de documento?**
R: Não! Só atualiza o DynamoDB.

**P: Posso usar minha demo Streamlit atual?**
R: Sim! Substitua a chamada ao Bedrock por uma chamada à API.

**P: E se eu quiser validações customizadas?**
R: Adicione no template ou faça post-processing na Lambda.

**P: Quanto custa processar 1000 documentos?**
R: ~$3-5 (principalmente Bedrock).

**P: Posso usar outro modelo além do Claude?**
R: Sim, edite `terraform/variables.tf` e mude `bedrock_model_id`.
