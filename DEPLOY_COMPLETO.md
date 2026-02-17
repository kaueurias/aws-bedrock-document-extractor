# Deploy Completo - Solução com Interface Web

## Resumo da Solução

Você terá:
1. **Interface Web** (igual à sua demo FB60) hospedada no S3
2. **API REST** serverless (Lambda + API Gateway)
3. **Extração de dados** via Bedrock
4. **Armazenamento** no S3 e DynamoDB

## Como Funciona

```
Usuário acessa URL
       ↓
Interface Web (S3)
  - Dropdown com tipos de documentos
  - Upload de PDF
  - Visualização inline do PDF
  - Botão "Processar"
       ↓
API Gateway
       ↓
Lambda (processa com Bedrock)
       ↓
Retorna JSON
       ↓
Interface mostra resultado
  - JSON formatado
  - Tabela com dados
```

## Deploy (5 minutos)

### 1. Execute o deploy

```bash
cd generic-doc-extractor
scripts\deploy.bat  # Windows
# ou
./scripts/deploy.sh  # Linux/Mac
```

### 2. Aguarde a conclusão

Você verá:
```
✅ Deploy concluído com sucesso!

📋 Informações da infraestrutura:
   API URL: https://abc123.execute-api.us-east-1.amazonaws.com
   Website URL: http://doc-extractor-web-xyz.s3-website-us-east-1.amazonaws.com
   S3 Bucket: doc-extractor-abc123
   DynamoDB Table: doc-extractor-templates
```

### 3. Acesse a interface

Copie a **Website URL** e abra no navegador.

Você verá uma interface igual à sua demo FB60:
- Sidebar com dropdown de tipos de documentos
- Upload de arquivo
- Visualização do PDF inline
- Painel de extração de dados

## Usando a Interface

### 1. Selecione o tipo de documento
- Boleto
- Fatura
- Documento de Identidade
- Certidão de Imóvel
- Contrato
- Nota Fiscal
- Guia de Imposto

### 2. Faça upload do PDF
- Clique em "Selecione o arquivo PDF"
- Escolha seu documento
- O PDF aparecerá na visualização

### 3. Clique em "Processar Documento"
- Aguarde o processamento (5-15 segundos)
- Veja o resultado:
  - JSON completo
  - Tabela formatada com os dados

## Personalizando

### Adicionar novo tipo de documento

```bash
python scripts/setup_templates.py
```

Ou manualmente no DynamoDB:
```python
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'recibo',
    'fields': ['numero', 'valor', 'data', 'pagador'],
    'validation': {'valor': 'numeric', 'data': 'date'}
})
```

Depois, edite `web/app.html` e adicione a opção:
```html
<option value="recibo">🧾 Recibo</option>
```

Faça upload novamente:
```bash
cd terraform
terraform apply -auto-approve
```

### Customizar visual

Edite `web/styles.css` e ajuste cores, fontes, etc.

Depois:
```bash
cd terraform
terraform apply -auto-approve
```

## Compartilhando com Usuários

### Opção 1: URL direta do S3
```
http://doc-extractor-web-xyz.s3-website-us-east-1.amazonaws.com
```

Pros:
- Gratuito
- Simples

Contras:
- URL feia
- Sem HTTPS

### Opção 2: CloudFront + Domínio customizado (Recomendado)

Adicione ao `terraform/main.tf`:

```hcl
resource "aws_cloudfront_distribution" "website" {
  enabled = true
  default_root_object = "app.html"

  origin {
    domain_name = aws_s3_bucket.website.bucket_regional_domain_name
    origin_id   = "S3-Website"
  }

  default_cache_behavior {
    allowed_methods  = ["GET", "HEAD"]
    cached_methods   = ["GET", "HEAD"]
    target_origin_id = "S3-Website"
    
    forwarded_values {
      query_string = false
      cookies {
        forward = "none"
      }
    }
    
    viewer_protocol_policy = "redirect-to-https"
  }

  restrictions {
    geo_restriction {
      restriction_type = "none"
    }
  }

  viewer_certificate {
    cloudfront_default_certificate = true
  }
}

output "cloudfront_url" {
  value = aws_cloudfront_distribution.website.domain_name
}
```

Depois:
```bash
terraform apply -auto-approve
```

Você terá:
```
https://d123abc.cloudfront.net
```

### Opção 3: Domínio próprio

1. Registre um domínio (Route 53 ou outro)
2. Adicione certificado SSL (ACM)
3. Configure CloudFront com o domínio

Resultado:
```
https://extrator.suaempresa.com
```

## Custos

### Infraestrutura
- S3 (website): $0.023/GB (~$0.01/mês)
- Lambda: $0.20/1K requisições
- Bedrock: $0.003/página
- API Gateway: $1.00/milhão requisições
- CloudFront (opcional): $0.085/GB

### Exemplo: 1000 documentos/mês
- S3: $0.01
- Lambda: $0.20
- Bedrock: $3.00
- API Gateway: $0.001
- **Total: ~$3.21/mês**

### Com CloudFront: +$0.50/mês

## Monitoramento

### Ver logs em tempo real
```bash
aws logs tail /aws/lambda/doc-extractor-extractor --follow
```

### Ver acessos ao site
```bash
aws s3api get-bucket-logging --bucket doc-extractor-web-xyz
```

### Métricas
- AWS Console → CloudWatch → Dashboards
- Adicione métricas da Lambda e API Gateway

## Segurança

### Adicionar autenticação (opcional)

Para restringir acesso, adicione Cognito:

```hcl
resource "aws_cognito_user_pool" "pool" {
  name = "doc-extractor-users"
}

resource "aws_cognito_user_pool_client" "client" {
  name         = "doc-extractor-client"
  user_pool_id = aws_cognito_user_pool.pool.id
}
```

Depois, adicione login na interface web.

### Limitar taxa de requisições

Adicione ao API Gateway:
```hcl
resource "aws_apigatewayv2_stage" "default" {
  # ... configuração existente ...
  
  default_route_settings {
    throttling_burst_limit = 100
    throttling_rate_limit  = 50
  }
}
```

## Troubleshooting

### Site não carrega
```bash
# Verifique se os arquivos foram enviados
aws s3 ls s3://doc-extractor-web-xyz/

# Deve mostrar:
# app.html
# app.js
# styles.css
```

### API não responde
```bash
# Teste a API diretamente
curl https://[API_URL]/extract?type=boleto
```

### PDF não aparece
- Verifique se o navegador suporta PDF inline
- Tente outro navegador (Chrome recomendado)

## Próximos Passos

1. ✅ Deploy concluído
2. ✅ Interface funcionando
3. 📖 Teste com seus documentos
4. 🎨 Customize o visual se necessário
5. 🔐 Adicione autenticação se necessário
6. 🌐 Configure domínio próprio (opcional)
7. 📊 Configure monitoramento
8. 🚀 Compartilhe com usuários!

## Resumo de URLs

Após o deploy, você terá:

- **Interface Web**: http://doc-extractor-web-xyz.s3-website-us-east-1.amazonaws.com
- **API REST**: https://abc123.execute-api.us-east-1.amazonaws.com
- **CloudWatch Logs**: /aws/lambda/doc-extractor-extractor

Compartilhe a URL da interface web com seus usuários!
