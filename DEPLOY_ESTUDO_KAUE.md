# Deploy na Conta Estudo_Kaue (586794452091)

## Passo 1: Configure as Credenciais AWS

### Opção A: SSO (Recomendado)
```bash
aws configure sso --profile Estudo_Kaue
# Siga as instruções para configurar SSO

# Depois faça login
aws sso login --profile Estudo_Kaue
```

### Opção B: Credenciais Diretas
```bash
aws configure --profile Estudo_Kaue
# AWS Access Key ID: [sua access key]
# AWS Secret Access Key: [sua secret key]
# Default region: us-east-1
# Default output format: json
```

### Verificar se está configurado
```bash
$env:AWS_PROFILE="Estudo_Kaue"
aws sts get-caller-identity
```

Deve retornar:
```json
{
    "UserId": "...",
    "Account": "586794452091",
    "Arn": "arn:aws:iam::586794452091:user/kaue_urias_adm"
}
```

## Passo 2: Verificar Acesso ao Bedrock

```bash
aws bedrock list-foundation-models --region us-east-1 --query "modelSummaries[?contains(modelId, 'claude')].modelId"
```

Se não retornar modelos Claude:
1. Acesse: https://console.aws.amazon.com/bedrock/
2. Vá em "Model access"
3. Clique em "Request model access"
4. Selecione os modelos Claude (Opus, Sonnet, Haiku)
5. Aguarde aprovação (~5 minutos)

## Passo 3: Deploy

```bash
cd generic-doc-extractor

# Windows
$env:AWS_PROFILE="Estudo_Kaue"
scripts\deploy.bat

# Ou manualmente
cd terraform
terraform init
terraform apply -auto-approve
```

## Passo 4: Aguarde a Conclusão

O deploy leva 3-5 minutos. Você verá:

```
✅ Deploy concluído com sucesso!

📋 Informações da infraestrutura:
   API URL: https://abc123.execute-api.us-east-1.amazonaws.com
   Website URL: http://doc-extractor-web-xyz.s3-website-us-east-1.amazonaws.com
   S3 Bucket: doc-extractor-abc123
   DynamoDB Table: doc-extractor-templates
```

## Passo 5: Acesse a Interface

Copie a **Website URL** e abra no navegador.

## Passo 6: Teste

1. Selecione "Fatura" no dropdown
2. Faça upload de um PDF de teste
3. Clique em "Processar Documento"
4. Veja o resultado!

## Troubleshooting

### Erro: "ExpiredToken"
```bash
aws sso login --profile Estudo_Kaue
```

### Erro: "Bedrock model not found"
Solicite acesso aos modelos Claude no console AWS (Passo 2)

### Erro: "Insufficient permissions"
Verifique se o usuário tem as permissões:
- Lambda: CreateFunction, UpdateFunction
- API Gateway: CreateApi
- S3: CreateBucket, PutObject
- DynamoDB: CreateTable
- Bedrock: InvokeModel

### Ver logs
```bash
$env:AWS_PROFILE="Estudo_Kaue"
aws logs tail /aws/lambda/doc-extractor-extractor --follow
```

## Recursos Criados

Na conta 586794452091 serão criados:
- 1 Lambda Function
- 1 API Gateway
- 2 S3 Buckets (documentos + website)
- 1 DynamoDB Table
- IAM Roles e Policies

## Custos Estimados

- Primeiros 1000 documentos: ~$3-5/mês
- Free tier cobre os primeiros testes

## Limpar Tudo (Quando Terminar)

```bash
$env:AWS_PROFILE="Estudo_Kaue"
cd terraform
terraform destroy -auto-approve
```

## Comandos Úteis

```bash
# Ver recursos criados
aws lambda list-functions --query "Functions[?contains(FunctionName, 'doc-extractor')]"
aws s3 ls | findstr doc-extractor
aws dynamodb list-tables --query "TableNames[?contains(@, 'doc-extractor')]"

# Ver custos
aws ce get-cost-and-usage --time-period Start=2024-02-01,End=2024-02-28 --granularity MONTHLY --metrics BlendedCost

# Testar API
curl -X POST "https://[API_URL]/extract?type=boleto" -H "Content-Type: application/pdf" --data-binary @documento.pdf
```

## Próximos Passos

1. ✅ Deploy concluído
2. ✅ Interface acessível
3. 📖 Teste com documentos reais
4. 🎨 Customize se necessário
5. 🚀 Compartilhe a URL com usuários!
