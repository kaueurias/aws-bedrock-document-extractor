# Demo Rápida - 10 Minutos

## Objetivo
Subir a infraestrutura e processar seu primeiro documento em 10 minutos.

## Pré-requisitos (2 min)

```bash
# 1. Verifique AWS CLI
aws --version
# Se não tiver: https://aws.amazon.com/cli/

# 2. Verifique Terraform
terraform --version
# Se não tiver: https://www.terraform.io/downloads

# 3. Configure AWS (se ainda não fez)
aws configure
# Ou se usa SSO:
aws sso login --profile seu-perfil
```

## Passo 1: Deploy (3-5 min)

```bash
# Entre no diretório
cd generic-doc-extractor

# Windows
scripts\deploy.bat

# Linux/Mac
chmod +x scripts/deploy.sh
./scripts/deploy.sh
```

**Aguarde a mensagem:**
```
✅ Deploy concluído com sucesso!

📋 Informações da infraestrutura:
   API URL: https://abc123xyz.execute-api.us-east-1.amazonaws.com
   S3 Bucket: doc-extractor-abc123
   DynamoDB Table: doc-extractor-templates
```

**Copie a API URL!** Você vai usar ela agora.

## Passo 2: Teste com um Documento (1 min)

### Opção A - Via Python (Recomendado)

```bash
# Teste com um dos seus PDFs existentes
python examples/test_api.py \
  https://abc123xyz.execute-api.us-east-1.amazonaws.com \
  ../docs/1900165025\ -\ FATURA.pdf \
  fatura
```

### Opção B - Via cURL

```bash
curl -X POST "https://abc123xyz.execute-api.us-east-1.amazonaws.com/extract?type=fatura" \
  -H "Content-Type: application/pdf" \
  --data-binary @"../docs/1900165025 - FATURA.pdf"
```

### Opção C - Via Interface Web

1. Abra `web/index.html` em um editor
2. Substitua `API_ENDPOINT_PLACEHOLDER` pela sua API URL
3. Abra o arquivo no navegador
4. Faça upload de um PDF
5. Clique em "Extrair Dados"

## Passo 3: Veja o Resultado (1 min)

Você receberá algo assim:

```json
{
  "success": true,
  "document_type": "fatura",
  "data": {
    "numero_fatura": "1900165025",
    "cnpj_emissor": "12.345.678/0001-90",
    "razao_social_emissor": "Empresa XYZ Ltda",
    "cnpj_destinatario": "17.546.974/0001-00",
    "razao_social_destinatario": "TENDA",
    "valor_total": "R$ 1.234,56",
    "data_emissao": "15/01/2024",
    "data_vencimento": "15/02/2024",
    "forma_pagamento": "Boleto",
    "dados_bancarios": {
      "banco": "Banco do Brasil",
      "agencia": "1234-5",
      "conta": "12345-6"
    },
    "itens": null
  },
  "s3_location": "s3://doc-extractor-abc123/processed/fatura/2024-02-17T10:30:00.json"
}
```

## Passo 4: Teste Outros Tipos (2 min)

```bash
# Boleto
python examples/test_api.py \
  https://[API_URL] \
  ../docs/1907820929\ -\ BOLETO.pdf \
  boleto

# Guia de Imposto
python examples/test_api.py \
  https://[API_URL] \
  "../docs/0080 - 100238843  - GUIA IMPOSTO.pdf" \
  guia_imposto

# Nota de Débito (como fatura)
python examples/test_api.py \
  https://[API_URL] \
  "../docs/1901104664 - NOTA DE DÉBITO.pdf" \
  fatura
```

## Passo 5: Processamento em Lote (Opcional - 2 min)

```bash
# Processa TODOS os PDFs da pasta docs/
python examples/batch_process.py \
  https://[API_URL] \
  ../docs \
  fatura

# Resultado salvo em: batch_results.json
```

## Verificar Custos

```bash
# Veja quanto você gastou (provavelmente $0.00 nos primeiros testes)
aws ce get-cost-and-usage \
  --time-period Start=2024-02-17,End=2024-02-18 \
  --granularity DAILY \
  --metrics BlendedCost \
  --group-by Type=SERVICE
```

## Monitorar Logs

```bash
# Veja os logs da Lambda em tempo real
aws logs tail /aws/lambda/doc-extractor-extractor --follow
```

## Adicionar Tipo Customizado (Opcional - 3 min)

```python
# Crie um arquivo: add_custom_type.py
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'recibo_aluguel',
    'fields': [
        'numero_recibo',
        'mes_referencia',
        'valor_aluguel',
        'valor_total',
        'locador',
        'locatario',
        'data_pagamento'
    ],
    'validation': {
        'valor_total': 'numeric',
        'data_pagamento': 'date'
    }
})

print("✅ Template 'recibo_aluguel' adicionado!")
```

Execute:
```bash
python add_custom_type.py
```

Teste:
```bash
curl -X POST "https://[API_URL]/extract?type=recibo_aluguel" \
  --data-binary @meu_recibo.pdf
```

## Limpar Tudo (Quando Terminar)

```bash
# Remove TODA a infraestrutura
cd terraform
terraform destroy -auto-approve

# Ou use o script
cd ..
scripts\destroy.bat  # Windows
./scripts/destroy.sh  # Linux/Mac
```

## Troubleshooting

### Erro: "AWS CLI não configurado"
```bash
aws configure
# Insira: Access Key, Secret Key, Region (us-east-1)
```

### Erro: "Terraform não encontrado"
```bash
# Windows (Chocolatey)
choco install terraform

# Mac (Homebrew)
brew install terraform

# Linux
wget https://releases.hashicorp.com/terraform/1.7.0/terraform_1.7.0_linux_amd64.zip
unzip terraform_1.7.0_linux_amd64.zip
sudo mv terraform /usr/local/bin/
```

### Erro: "Bedrock model not found"
Verifique se você tem acesso ao modelo na região us-east-1:
```bash
aws bedrock list-foundation-models --region us-east-1 | grep claude
```

Se não tiver acesso, solicite no console AWS:
1. AWS Console → Bedrock → Model access
2. Request access para Claude models

### Erro: "Lambda timeout"
Documento muito grande. Aumente o timeout:
```hcl
# terraform/main.tf - linha ~80
resource "aws_lambda_function" "extractor" {
  timeout = 120  # Aumenta de 60 para 120 segundos
}
```

Depois:
```bash
cd terraform
terraform apply -auto-approve
```

## Próximos Passos

1. ✅ Infraestrutura funcionando
2. ✅ Primeiro documento processado
3. 📖 Leia [COMO_FUNCIONA.md](COMO_FUNCIONA.md) para entender a arquitetura
4. 📖 Veja [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) para mais exemplos
5. 🔧 Configure templates customizados conforme necessário
6. 🚀 Integre com sua aplicação

## Resumo de Comandos

```bash
# Deploy
cd generic-doc-extractor && scripts\deploy.bat

# Teste
python examples/test_api.py [API_URL] documento.pdf boleto

# Lote
python examples/batch_process.py [API_URL] ./docs fatura

# Logs
aws logs tail /aws/lambda/doc-extractor-extractor --follow

# Destroy
scripts\destroy.bat
```

## Tempo Total: ~10 minutos ✅

- Deploy: 3-5 min
- Primeiro teste: 1 min
- Testes adicionais: 2-3 min
- Exploração: 2-3 min
