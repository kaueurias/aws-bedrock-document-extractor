# Guia de Migração - Demo Atual → Solução Genérica

## Diferenças Principais

| Aspecto | Demo Atual | Solução Genérica |
|---------|------------|------------------|
| Interface | Streamlit local | API REST + Web UI |
| Infraestrutura | Local | AWS Serverless |
| Escalabilidade | 1 usuário | Ilimitada |
| Tipos de docs | FB60/SAP específico | 7+ tipos genéricos |
| Configuração | Hardcoded | Templates DynamoDB |
| Deploy | Manual | Terraform (3 min) |

## Mapeamento de Funcionalidades

### 1. Upload de Documento
**Antes (Streamlit):**
```python
uploaded_file = st.file_uploader("PDF:", type=["pdf"])
pdf_bytes = uploaded_file.read()
```

**Depois (API):**
```bash
curl -X POST https://api.../extract?type=boleto \
  -H "Content-Type: application/pdf" \
  --data-binary @documento.pdf
```

### 2. Processamento Bedrock
**Antes:**
```python
bedrock_client = boto3.client('bedrock-runtime')
response = bedrock_client.converse(...)
```

**Depois:**
- Mesma lógica, mas na Lambda
- Templates dinâmicos do DynamoDB
- Prompt construído automaticamente

### 3. Exibição de Resultados
**Antes:**
```python
st.json(resultado)
st.dataframe(dados)
```

**Depois:**
- JSON via API
- Interface web opcional
- Integração com qualquer frontend

## Migração de Templates

### Template FB60/SAP Atual
```python
SYSTEM_PROMPT = """
Extraia: cnpj_fornecedor, cnpj_tenda, valor_total...
"""
```

### Novo Template Genérico
```json
{
  "document_type": "fatura_sap",
  "fields": [
    "cnpj_fornecedor",
    "cnpj_tenda",
    "valor_total",
    "tipo_documento_sap"
  ],
  "validation": {
    "cnpj_fornecedor": "cnpj",
    "valor_total": "numeric"
  }
}
```

### Como Adicionar Template FB60
```python
# examples/configure_template.py
configure_template(
    table_name='doc-extractor-templates',
    document_type='fb60_sap',
    fields=[
        'cnpj_fornecedor',
        'cnpj_tenda',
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
        'valor_total': 'numeric',
        'data_vencimento': 'date'
    }
)
```

## Passo a Passo da Migração

### 1. Deploy da Infraestrutura
```bash
cd generic-doc-extractor
scripts/deploy.bat  # Windows
# ou
./scripts/deploy.sh  # Linux/Mac
```

### 2. Configurar Template FB60
```bash
python examples/configure_template.py
```

### 3. Testar com Documentos Existentes
```bash
python examples/test_api.py \
  https://[API_URL] \
  ../docs/1900165025\ -\ FATURA.pdf \
  fb60_sap
```

### 4. Processar Lote
```bash
python examples/batch_process.py \
  https://[API_URL] \
  ../docs \
  fb60_sap
```

## Vantagens da Nova Solução

1. **Serverless**: Sem servidor para gerenciar
2. **Escalável**: Processa milhares de docs simultaneamente
3. **Genérica**: Adicione novos tipos sem código
4. **Rápida**: Deploy em 3-5 minutos
5. **Econômica**: Pay-per-use, ~$5-10/mês
6. **Flexível**: API REST para qualquer integração

## Mantendo Funcionalidades Específicas

Se precisar manter lógica específica do FB60 (validações, CNPJ Tenda, etc):

1. Crie template customizado
2. Adicione validações no prompt
3. Use post-processing na Lambda se necessário

## Rollback

Para voltar à demo atual:
```bash
cd generic-doc-extractor/terraform
terraform destroy -auto-approve
```

Seus arquivos originais permanecem intactos no diretório raiz.
