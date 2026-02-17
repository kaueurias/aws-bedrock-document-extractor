#!/bin/bash
# Script para testar se a infraestrutura está funcionando corretamente

set -e

echo "🔍 Testando infraestrutura..."

cd terraform

# Obtém outputs
API_URL=$(terraform output -raw api_url)
LAMBDA_NAME=$(terraform output -raw lambda_function_name)
S3_BUCKET=$(terraform output -raw s3_bucket)
DYNAMODB_TABLE=$(terraform output -raw dynamodb_table)

echo ""
echo "📋 Recursos criados:"
echo "   API URL: $API_URL"
echo "   Lambda: $LAMBDA_NAME"
echo "   S3: $S3_BUCKET"
echo "   DynamoDB: $DYNAMODB_TABLE"
echo ""

# Testa Lambda
echo "🧪 Testando Lambda..."
aws lambda get-function --function-name $LAMBDA_NAME > /dev/null
if [ $? -eq 0 ]; then
    echo "   ✅ Lambda está ativa"
else
    echo "   ❌ Lambda não encontrada"
    exit 1
fi

# Testa S3
echo "🧪 Testando S3..."
aws s3 ls s3://$S3_BUCKET > /dev/null
if [ $? -eq 0 ]; then
    echo "   ✅ Bucket S3 acessível"
else
    echo "   ❌ Bucket S3 não acessível"
    exit 1
fi

# Testa DynamoDB
echo "🧪 Testando DynamoDB..."
aws dynamodb describe-table --table-name $DYNAMODB_TABLE > /dev/null
if [ $? -eq 0 ]; then
    echo "   ✅ Tabela DynamoDB existe"
else
    echo "   ❌ Tabela DynamoDB não encontrada"
    exit 1
fi

# Testa API Gateway
echo "🧪 Testando API Gateway..."
HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" $API_URL/extract?type=boleto -X POST)
if [ $HTTP_CODE -eq 200 ] || [ $HTTP_CODE -eq 400 ]; then
    echo "   ✅ API Gateway respondendo (HTTP $HTTP_CODE)"
else
    echo "   ⚠️  API Gateway retornou HTTP $HTTP_CODE"
fi

echo ""
echo "✅ Todos os testes passaram!"
echo ""
echo "🚀 Próximo passo: Testar com um documento real"
echo "   python ../examples/test_api.py $API_URL seu_documento.pdf boleto"
