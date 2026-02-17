# Checklist de Deploy

Use este checklist para garantir que tudo está funcionando corretamente.

## Pré-Deploy

- [ ] AWS CLI instalado e configurado
  ```bash
  aws --version
  aws sts get-caller-identity
  ```

- [ ] Terraform instalado
  ```bash
  terraform --version
  ```

- [ ] Acesso ao Bedrock habilitado
  ```bash
  aws bedrock list-foundation-models --region us-east-1 | grep claude
  ```

- [ ] Permissões IAM adequadas
  - Lambda: CreateFunction, UpdateFunction
  - API Gateway: CreateApi, CreateRoute
  - S3: CreateBucket, PutObject
  - DynamoDB: CreateTable, PutItem
  - Bedrock: InvokeModel

## Deploy

- [ ] Clonar/baixar o projeto
  ```bash
  cd generic-doc-extractor
  ```

- [ ] Revisar variáveis (opcional)
  ```bash
  cp terraform/terraform.tfvars.example terraform/terraform.tfvars
  # Editar terraform.tfvars se necessário
  ```

- [ ] Executar deploy
  ```bash
  # Windows
  scripts\deploy.bat
  
  # Linux/Mac
  chmod +x scripts/deploy.sh
  ./scripts/deploy.sh
  ```

- [ ] Anotar outputs
  - [ ] API URL: ___________________________________
  - [ ] S3 Bucket: ___________________________________
  - [ ] DynamoDB Table: ___________________________________

## Pós-Deploy

- [ ] Testar infraestrutura
  ```bash
  # Windows
  scripts\test_infrastructure.bat
  
  # Linux/Mac
  chmod +x scripts/test_infrastructure.sh
  ./scripts/test_infrastructure.sh
  ```

- [ ] Popular templates (se necessário)
  ```bash
  python scripts/setup_templates.py
  ```

- [ ] Testar com documento real
  ```bash
  python examples/test_api.py [API_URL] documento.pdf boleto
  ```

- [ ] Verificar logs
  ```bash
  aws logs tail /aws/lambda/doc-extractor-extractor --follow
  ```

## Validação

- [ ] API responde corretamente
  ```bash
  curl -X POST "[API_URL]/extract?type=boleto" \
    -H "Content-Type: application/pdf" \
    --data-binary @documento.pdf
  ```

- [ ] Dados extraídos estão corretos
  - [ ] Campos obrigatórios presentes
  - [ ] Formatos válidos
  - [ ] Valores fazem sentido

- [ ] Documento salvo no S3 (se configurado)
  ```bash
  aws s3 ls s3://[BUCKET]/processed/
  ```

- [ ] Templates disponíveis no DynamoDB
  ```bash
  aws dynamodb scan --table-name [TABLE] --select COUNT
  ```

## Configuração Adicional

- [ ] Configurar templates customizados
  ```bash
  python examples/configure_template.py
  ```

- [ ] Ajustar timeout da Lambda (se necessário)
  - Editar `terraform/main.tf`
  - Alterar `timeout = 60` para valor desejado
  - Executar `terraform apply`

- [ ] Configurar CORS (se necessário)
  - Editar `terraform/main.tf`
  - Ajustar `cors_configuration`

- [ ] Configurar interface web
  - Editar `web/index.html`
  - Substituir `API_ENDPOINT_PLACEHOLDER` pela API URL

## Monitoramento

- [ ] Configurar alarmes CloudWatch (opcional)
  ```bash
  aws cloudwatch put-metric-alarm \
    --alarm-name doc-extractor-errors \
    --metric-name Errors \
    --namespace AWS/Lambda \
    --statistic Sum \
    --period 300 \
    --threshold 5 \
    --comparison-operator GreaterThanThreshold
  ```

- [ ] Configurar dashboard (opcional)
  - AWS Console → CloudWatch → Dashboards
  - Adicionar métricas da Lambda

## Troubleshooting

### Erro: "AWS CLI não configurado"
```bash
aws configure
# Inserir: Access Key, Secret Key, Region (us-east-1)
```

### Erro: "Terraform state locked"
```bash
cd terraform
terraform force-unlock [LOCK_ID]
```

### Erro: "Bedrock model not found"
1. AWS Console → Bedrock → Model access
2. Request access para Claude models
3. Aguardar aprovação (~5 minutos)

### Erro: "Lambda timeout"
```hcl
# terraform/main.tf
resource "aws_lambda_function" "extractor" {
  timeout = 120  # Aumentar de 60 para 120
}
```

### Erro: "DynamoDB table not found"
```bash
python scripts/setup_templates.py
```

## Limpeza (Quando Terminar)

- [ ] Backup de dados importantes (se houver)
  ```bash
  aws s3 sync s3://[BUCKET] ./backup
  ```

- [ ] Destruir infraestrutura
  ```bash
  # Windows
  scripts\destroy.bat
  
  # Linux/Mac
  ./scripts/destroy.sh
  ```

- [ ] Verificar remoção
  ```bash
  aws lambda list-functions | grep doc-extractor
  aws s3 ls | grep doc-extractor
  aws dynamodb list-tables | grep doc-extractor
  ```

## Custos Esperados

- [ ] Primeiro mês (free tier): ~$0-2
- [ ] Uso moderado (1000 docs/mês): ~$5-10
- [ ] Uso intenso (10000 docs/mês): ~$30-50

## Próximos Passos

- [ ] Integrar com sistema existente
- [ ] Configurar CI/CD (opcional)
- [ ] Adicionar autenticação (API Key, Cognito)
- [ ] Configurar backup automático
- [ ] Documentar casos de uso específicos

## Notas

Data do deploy: _______________
Versão: _______________
Responsável: _______________
Observações: _______________________________________________
_______________________________________________
_______________________________________________
