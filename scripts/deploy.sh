#!/bin/bash
set -e

echo "🚀 Iniciando deploy da solução..."

# Verifica se AWS CLI está configurado
if ! aws sts get-caller-identity &> /dev/null; then
    echo "❌ AWS CLI não configurado. Execute: aws configure"
    exit 1
fi

echo "✅ Credenciais AWS verificadas"

# Navega para o diretório terraform
cd terraform

# Inicializa Terraform
echo "📦 Inicializando Terraform..."
terraform init

# Valida configuração
echo "🔍 Validando configuração..."
terraform validate

# Aplica infraestrutura
echo "🏗️  Criando infraestrutura AWS..."
terraform apply -auto-approve

# Obtém outputs
API_URL=$(terraform output -raw api_url)
S3_BUCKET=$(terraform output -raw s3_bucket)
DYNAMODB_TABLE=$(terraform output -raw dynamodb_table)

echo ""
echo "✅ Deploy concluído com sucesso!"
echo ""
echo "📋 Informações da infraestrutura:"
echo "   API URL: $API_URL"
echo "   S3 Bucket: $S3_BUCKET"
echo "   DynamoDB Table: $DYNAMODB_TABLE"
echo ""
echo "🌐 Para testar:"
echo "   curl -X POST $API_URL/extract?type=boleto -F 'file=@documento.pdf'"
echo ""
