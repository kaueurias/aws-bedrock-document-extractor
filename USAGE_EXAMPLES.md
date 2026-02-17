# Exemplos de Uso

## 1. Extração Simples via cURL

```bash
# Boleto
curl -X POST https://[API_URL]/extract?type=boleto \
  -H "Content-Type: application/pdf" \
  --data-binary @boleto.pdf

# Fatura
curl -X POST https://[API_URL]/extract?type=fatura \
  -H "Content-Type: application/pdf" \
  --data-binary @fatura.pdf

# Documento de Identidade
curl -X POST https://[API_URL]/extract?type=identidade \
  -H "Content-Type: application/pdf" \
  --data-binary @rg.pdf
```

## 2. Python

```python
import requests
import base64

def extract_document(api_url, pdf_path, doc_type):
    with open(pdf_path, 'rb') as f:
        pdf_bytes = f.read()
    
    pdf_base64 = base64.b64encode(pdf_bytes).decode('utf-8')
    
    response = requests.post(
        f"{api_url}/extract?type={doc_type}",
        headers={'Content-Type': 'application/pdf'},
        data=pdf_base64
    )
    
    return response.json()

# Uso
result = extract_document(
    'https://xyz.execute-api.us-east-1.amazonaws.com',
    'documento.pdf',
    'boleto'
)

print(result['data'])
```

## 3. JavaScript/Node.js

```javascript
const fs = require('fs');
const axios = require('axios');

async function extractDocument(apiUrl, pdfPath, docType) {
  const pdfBuffer = fs.readFileSync(pdfPath);
  const pdfBase64 = pdfBuffer.toString('base64');
  
  const response = await axios.post(
    `${apiUrl}/extract?type=${docType}`,
    pdfBase64,
    {
      headers: { 'Content-Type': 'application/pdf' }
    }
  );
  
  return response.data;
}

// Uso
extractDocument(
  'https://xyz.execute-api.us-east-1.amazonaws.com',
  'documento.pdf',
  'fatura'
).then(result => console.log(result.data));
```

## 4. PowerShell

```powershell
$apiUrl = "https://xyz.execute-api.us-east-1.amazonaws.com"
$pdfPath = "C:\docs\boleto.pdf"
$docType = "boleto"

$pdfBytes = [System.IO.File]::ReadAllBytes($pdfPath)
$pdfBase64 = [Convert]::ToBase64String($pdfBytes)

$response = Invoke-RestMethod `
  -Uri "$apiUrl/extract?type=$docType" `
  -Method Post `
  -Headers @{"Content-Type"="application/pdf"} `
  -Body $pdfBase64

$response.data | ConvertTo-Json
```

## 5. Integração com Streamlit

```python
import streamlit as st
import requests
import base64

st.title("Extração de Documentos")

API_URL = "https://xyz.execute-api.us-east-1.amazonaws.com"

doc_type = st.selectbox("Tipo", ["boleto", "fatura", "identidade"])
uploaded_file = st.file_uploader("PDF", type=["pdf"])

if uploaded_file and st.button("Extrair"):
    pdf_bytes = uploaded_file.read()
    pdf_base64 = base64.b64encode(pdf_bytes).decode('utf-8')
    
    response = requests.post(
        f"{API_URL}/extract?type={doc_type}",
        headers={'Content-Type': 'application/pdf'},
        data=pdf_base64
    )
    
    if response.status_code == 200:
        st.json(response.json()['data'])
    else:
        st.error(response.text)
```

## 6. Processamento em Lote

```bash
# Processar todos os PDFs de uma pasta
python examples/batch_process.py \
  https://[API_URL] \
  ./documentos \
  boleto
```

## 7. Configurar Template Customizado

```python
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'meu_documento',
    'fields': ['campo1', 'campo2', 'campo3'],
    'validation': {
        'campo1': 'numeric',
        'campo2': 'date'
    }
})
```

## 8. Resposta da API

```json
{
  "success": true,
  "document_type": "boleto",
  "data": {
    "codigo_barras": "34191.79001 01043.510047 91020.150008 1 96610000050000",
    "linha_digitavel": "34191790010104351004791020150008196610000050000",
    "valor": "500.00",
    "vencimento": "15/03/2024",
    "beneficiario": "Empresa XYZ Ltda",
    "cnpj_beneficiario": "12.345.678/0001-90",
    "pagador": "João da Silva",
    "cpf_cnpj_pagador": "123.456.789-00"
  },
  "s3_location": "s3://doc-extractor-xyz/processed/boleto/2024-02-17T10:30:00.json"
}
```

## 9. Tratamento de Erros

```python
try:
    response = requests.post(...)
    
    if response.status_code == 200:
        data = response.json()
        if data['success']:
            print(data['data'])
        else:
            print(f"Erro: {data['error']}")
    else:
        print(f"HTTP {response.status_code}: {response.text}")
        
except requests.exceptions.Timeout:
    print("Timeout - documento muito grande")
except requests.exceptions.ConnectionError:
    print("Erro de conexão com a API")
```

## 10. Monitoramento

```bash
# CloudWatch Logs
aws logs tail /aws/lambda/doc-extractor-extractor --follow

# Métricas
aws cloudwatch get-metric-statistics \
  --namespace AWS/Lambda \
  --metric-name Invocations \
  --dimensions Name=FunctionName,Value=doc-extractor-extractor \
  --start-time 2024-02-17T00:00:00Z \
  --end-time 2024-02-17T23:59:59Z \
  --period 3600 \
  --statistics Sum
```
