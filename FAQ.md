# FAQ - Perguntas Frequentes

## Geral

### O que é esta solução?
Uma plataforma serverless na AWS para extração automática de dados de documentos PDF usando IA (AWS Bedrock/Claude). Você faz deploy uma vez e pode processar qualquer tipo de documento via API.

### Quanto custa?
- **Desenvolvimento/Teste**: ~$0-2/mês (free tier)
- **Uso moderado** (1000 docs/mês): ~$5-10/mês
- **Uso intenso** (10000 docs/mês): ~$30-50/mês

### Preciso saber programar?
Para usar: Não. Basta fazer o deploy e chamar a API.
Para customizar: Conhecimento básico de JSON ajuda.

## Deploy

### Quanto tempo leva o deploy?
3-5 minutos em média.

### Preciso de permissões especiais na AWS?
Sim, você precisa de permissões para criar:
- Lambda functions
- API Gateway
- S3 buckets
- DynamoDB tables
- Bedrock access

### Posso fazer deploy em outra região?
Sim, edite `terraform/variables.tf` e altere `aws_region`. Verifique se Bedrock está disponível na região escolhida.

### O deploy falhou, o que fazer?
1. Verifique os logs: `terraform show`
2. Verifique permissões IAM
3. Verifique se Bedrock está habilitado
4. Execute `terraform destroy` e tente novamente

## Uso

### Como adiciono um novo tipo de documento?
```python
import boto3
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'meu_tipo',
    'fields': ['campo1', 'campo2'],
    'validation': {'campo1': 'numeric'}
})
```

### Preciso redeployar para adicionar novo tipo?
Não! Só atualizar o DynamoDB.

### Qual o tamanho máximo de documento?
- Lambda: 6MB (payload)
- Bedrock: ~10MB (documento)
- Recomendado: <5MB para melhor performance

### Quanto tempo leva para processar?
- Documentos simples: 3-5 segundos
- Documentos complexos: 10-15 segundos
- Timeout configurado: 60 segundos (ajustável)

### Posso processar múltiplos documentos simultaneamente?
Sim! A Lambda escala automaticamente até 1000 execuções concorrentes.

### A API tem autenticação?
Por padrão não. Para adicionar:
- API Keys no API Gateway
- AWS Cognito
- Lambda Authorizer

## Tipos de Documentos

### Quais tipos vêm pré-configurados?
1. Boletos
2. Faturas
3. Documentos de identidade
4. Certidões de imóveis
5. Contratos
6. Notas fiscais
7. Guias de impostos

### Posso usar para documentos em inglês?
Sim, o Claude suporta múltiplos idiomas. Ajuste o prompt no template.

### E documentos escaneados (imagens)?
Funciona, mas a qualidade depende do OCR do PDF. Para melhor resultado, use PDFs nativos (não escaneados).

### Posso extrair tabelas?
Sim, o Claude consegue extrair dados tabulares. Especifique no template que deseja "itens" ou "tabela".

## Customização

### Como altero o modelo de IA?
Edite `terraform/variables.tf`:
```hcl
variable "bedrock_model_id" {
  default = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
}
```

Depois: `terraform apply`

### Posso adicionar validações customizadas?
Sim, de duas formas:
1. No template (validações simples)
2. Na Lambda (validações complexas - edite `handler.py`)

### Como salvo os documentos processados?
Por padrão, os resultados são salvos no S3. Para desabilitar, comente a seção de S3 no `handler.py`.

### Posso integrar com meu sistema?
Sim! A API REST pode ser chamada de qualquer linguagem/sistema.

## Segurança

### Os documentos ficam armazenados?
Opcionalmente no S3. Você pode desabilitar ou configurar lifecycle policies para deletar após X dias.

### É seguro enviar documentos sensíveis?
- Dados em trânsito: HTTPS (TLS 1.2+)
- Dados em repouso: S3 encryption
- Bedrock: Não armazena dados (processamento efêmero)

### Como adiciono autenticação?
```hcl
# terraform/main.tf
resource "aws_apigatewayv2_authorizer" "auth" {
  api_id           = aws_apigatewayv2_api.api.id
  authorizer_type  = "JWT"
  identity_sources = ["$request.header.Authorization"]
  # ... configuração JWT/Cognito
}
```

### Posso restringir acesso por IP?
Sim, via Resource Policy no API Gateway.

## Performance

### Como melhorar a velocidade?
1. Use modelo mais rápido (Haiku em vez de Opus)
2. Reduza campos no template
3. Aumente memória da Lambda
4. Use documentos menores

### A Lambda está com timeout, o que fazer?
```hcl
# terraform/main.tf
resource "aws_lambda_function" "extractor" {
  timeout = 120  # Aumenta de 60 para 120 segundos
  memory_size = 1024  # Aumenta de 512 para 1024 MB
}
```

### Como processar milhares de documentos?
Use o script de batch processing:
```bash
python examples/batch_process.py [API_URL] ./pasta_docs tipo_doc
```

## Custos

### Como monitoro os custos?
```bash
aws ce get-cost-and-usage \
  --time-period Start=2024-02-01,End=2024-02-28 \
  --granularity MONTHLY \
  --metrics BlendedCost \
  --group-by Type=SERVICE
```

### Qual serviço custa mais?
Bedrock (processamento de IA) é ~60-70% do custo total.

### Como reduzo custos?
1. Use modelo mais barato (Haiku)
2. Processe apenas campos necessários
3. Configure lifecycle no S3
4. Use DynamoDB on-demand (já configurado)

## Troubleshooting

### Erro: "Bedrock model not found"
1. AWS Console → Bedrock → Model access
2. Request access para Claude models
3. Aguarde aprovação (~5 minutos)

### Erro: "Lambda timeout"
Aumente o timeout no `terraform/main.tf` e execute `terraform apply`.

### Erro: "Invalid JSON response"
O modelo não retornou JSON válido. Possíveis causas:
- Documento muito complexo
- Prompt precisa de ajuste
- Modelo diferente do esperado

### Erro: "DynamoDB table not found"
Execute: `python scripts/setup_templates.py`

### Como vejo os logs?
```bash
aws logs tail /aws/lambda/doc-extractor-extractor --follow
```

## Integração

### Como integro com Streamlit?
Veja `examples/streamlit_integration.py`

### Como integro com React/Vue/Angular?
```javascript
const response = await fetch(`${API_URL}/extract?type=boleto`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/pdf' },
  body: pdfBase64
});
const result = await response.json();
```

### Como integro com Python?
```python
import requests
response = requests.post(
    f"{API_URL}/extract?type=boleto",
    headers={'Content-Type': 'application/pdf'},
    data=pdf_base64
)
```

### Como integro com PowerShell?
```powershell
$response = Invoke-RestMethod `
  -Uri "$API_URL/extract?type=boleto" `
  -Method Post `
  -Headers @{"Content-Type"="application/pdf"} `
  -Body $pdfBase64
```

## Migração

### Como migro da demo Streamlit atual?
Veja [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)

### Posso manter a demo atual funcionando?
Sim! Os arquivos originais não são alterados. A nova solução está em `generic-doc-extractor/`.

### Como mantenho a lógica específica do FB60?
Configure um template customizado com os campos específicos do FB60/SAP.

## Manutenção

### Preciso atualizar algo regularmente?
Não. A infraestrutura é serverless e se mantém automaticamente.

### Como faço backup?
```bash
# Backup do DynamoDB
aws dynamodb scan --table-name doc-extractor-templates > templates_backup.json

# Backup do S3
aws s3 sync s3://doc-extractor-xyz ./backup
```

### Como atualizo a Lambda?
1. Edite `lambda/handler.py`
2. Execute `terraform apply`

### Como monitoro a saúde do sistema?
```bash
# Métricas da Lambda
aws cloudwatch get-metric-statistics \
  --namespace AWS/Lambda \
  --metric-name Errors \
  --dimensions Name=FunctionName,Value=doc-extractor-extractor \
  --start-time $(date -u -d '1 hour ago' +%Y-%m-%dT%H:%M:%S) \
  --end-time $(date -u +%Y-%m-%dT%H:%M:%S) \
  --period 300 \
  --statistics Sum
```

## Suporte

### Onde encontro mais documentação?
- [README.md](README.md) - Visão geral
- [DEMO_RAPIDA.md](DEMO_RAPIDA.md) - Comece aqui
- [COMO_FUNCIONA.md](COMO_FUNCIONA.md) - Funcionamento detalhado
- [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) - Exemplos de uso
- [ARCHITECTURE.md](ARCHITECTURE.md) - Arquitetura técnica

### Como reporto um problema?
1. Verifique os logs: `aws logs tail /aws/lambda/doc-extractor-extractor`
2. Verifique este FAQ
3. Revise a documentação

### Posso contribuir com melhorias?
Sim! A solução é extensível. Adicione suas melhorias e compartilhe.
