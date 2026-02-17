# 🚀 COMECE AQUI - Solução Completa

## O Que Você Vai Ter

Uma aplicação web completa para extração de documentos, igual à sua demo FB60, mas:
- ✅ Hospedada na AWS (serverless)
- ✅ Acessível via URL pública
- ✅ Parametrizável (7+ tipos de documentos)
- ✅ Escalável (milhares de usuários simultâneos)
- ✅ Econômica (~$5/mês)

## Interface

A interface é IDÊNTICA à sua demo FB60:

```
┌─────────────────────────────────────────────────────────────┐
│  📄 Extração de Dados - Documentos                          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐  ┌────────────────────┐  ┌─────────────────┐ │
│  │ Sidebar  │  │  PDF Viewer        │  │  Resultado      │ │
│  │          │  │                    │  │                 │ │
│  │ Tipo:    │  │  [PDF inline]      │  │  JSON + Tabela  │ │
│  │ [v]      │  │                    │  │                 │ │
│  │          │  │                    │  │                 │ │
│  │ Upload:  │  │                    │  │                 │ │
│  │ [Browse] │  │                    │  │                 │ │
│  │          │  │                    │  │                 │ │
│  │ [Proces- │  │                    │  │                 │ │
│  │  sar]    │  │                    │  │                 │ │
│  └──────────┘  └────────────────────┘  └─────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

## Deploy em 3 Passos (5 minutos)

### 1. Configure AWS
```bash
aws configure
# Insira suas credenciais
```

### 2. Execute o deploy
```bash
cd generic-doc-extractor
scripts\deploy.bat  # Windows
```

### 3. Acesse a URL
```
✅ Deploy concluído!
Website URL: http://doc-extractor-web-xyz.s3-website-us-east-1.amazonaws.com
```

**Copie essa URL e compartilhe com seus usuários!**

## Como Usar

1. Abra a URL no navegador
2. Selecione o tipo de documento (dropdown)
3. Faça upload do PDF
4. Veja o PDF inline
5. Clique em "Processar Documento"
6. Veja o resultado (JSON + tabela)

## Tipos de Documentos Disponíveis

- 💰 Boleto
- 📋 Fatura
- 🪪 Documento de Identidade
- 🏠 Certidão de Imóvel
- 📝 Contrato
- 🧾 Nota Fiscal
- 🏛️ Guia de Imposto

## Adicionar Novo Tipo

```python
# Adicione no DynamoDB
import boto3
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'recibo',
    'fields': ['numero', 'valor', 'data'],
    'validation': {'valor': 'numeric'}
})
```

Edite `web/app.html`:
```html
<option value="recibo">🧾 Recibo</option>
```

Redeploy:
```bash
cd terraform
terraform apply -auto-approve
```

## Arquitetura

```
Usuário → S3 (Interface Web) → API Gateway → Lambda → Bedrock
                                                ↓
                                          DynamoDB (Templates)
                                                ↓
                                          S3 (Documentos)
```

## Custos

- **1000 documentos/mês**: ~$3-5
- **10000 documentos/mês**: ~$30-50
- **Infraestrutura 24/7**: $0 (serverless)

## Documentação

- 📖 [DEPLOY_COMPLETO.md](DEPLOY_COMPLETO.md) - Guia completo de deploy
- 📖 [COMO_FUNCIONA.md](COMO_FUNCIONA.md) - Entenda a arquitetura
- 📖 [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) - Exemplos de uso
- 📖 [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md) - Migrar da demo atual

## Diferenças vs Demo Atual

| Aspecto | Demo Atual | Nova Solução |
|---------|------------|--------------|
| Interface | Streamlit local | Web (S3) |
| Acesso | localhost | URL pública |
| Usuários | 1 | Ilimitado |
| Tipos docs | 1 (FB60) | 7+ (extensível) |
| Deploy | Manual | 5 minutos |
| Custo | Servidor 24/7 | ~$5/mês |

## Próximos Passos

1. ✅ Execute o deploy
2. ✅ Acesse a URL
3. ✅ Teste com seus documentos
4. 📖 Leia [DEPLOY_COMPLETO.md](DEPLOY_COMPLETO.md) para customizações
5. 🚀 Compartilhe com usuários!

## Suporte

- Logs: `aws logs tail /aws/lambda/doc-extractor-extractor --follow`
- Custos: AWS Console → Cost Explorer
- Métricas: AWS Console → CloudWatch

## Resumo

Você terá uma aplicação web profissional, hospedada na AWS, com interface igual à sua demo FB60, mas parametrizável e escalável. Deploy em 5 minutos, custo de ~$5/mês.

**Comece agora:**
```bash
cd generic-doc-extractor
scripts\deploy.bat
```
