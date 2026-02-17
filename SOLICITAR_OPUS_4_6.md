# Como Solicitar Acesso ao Claude Opus 4.6

O Claude Opus 4.6 requer acesso via AWS Marketplace. Siga estes passos:

## Passo 1: Acesse o Console AWS Bedrock

1. Abra: https://console.aws.amazon.com/bedrock/
2. Certifique-se de estar na região **us-east-1** (N. Virginia)
3. No menu lateral, clique em **Model access**

## Passo 2: Solicite Acesso ao Modelo

1. Clique no botão **"Manage model access"** ou **"Request model access"**
2. Procure por **"Claude Opus 4.6"** na lista
3. Marque a checkbox ao lado do modelo
4. Role até o final e clique em **"Request model access"** ou **"Save changes"**

## Passo 3: Aguarde Aprovação

- A aprovação geralmente é **instantânea** para modelos Claude
- Aguarde 1-2 minutos
- Atualize a página para ver o status mudar para **"Access granted"**

## Passo 4: Teste a Aplicação

Após a aprovação, teste novamente:
```
http://doc-extractor-web-20260217210616924100000001.s3-website-us-east-1.amazonaws.com
```

## Alternativa: Usar Claude 3.5 Haiku (Disponível Agora)

Se preferir não esperar, posso configurar para usar o **Claude 3.5 Haiku** que:
- ✅ Já está disponível na sua conta
- ✅ É mais rápido
- ✅ É mais barato
- ✅ Tem ótima qualidade para extração de dados

Para usar o Haiku, execute:
```bash
cd generic-doc-extractor/terraform
terraform apply -auto-approve -var="bedrock_model_id=anthropic.claude-3-5-haiku-20241022-v1:0"
```

## Verificar Status do Acesso

```bash
aws bedrock list-foundation-models --region us-east-1 --query "modelSummaries[?contains(modelId, 'opus-4-6')]"
```

Se retornar vazio, o acesso ainda não foi concedido.

## Troubleshooting

### Erro: "Model not found"
- O modelo ainda não está disponível na sua conta
- Solicite acesso via console (Passo 2)

### Erro: "AWS Marketplace subscription"
- Você precisa aceitar os termos do AWS Marketplace
- Acesse: https://aws.amazon.com/marketplace/pp/prodview-xxxxxxx
- Clique em "Continue to Subscribe"
- Aceite os termos

### Erro: "Access denied"
- Verifique se você tem permissões de administrador
- Ou peça para alguém com permissões solicitar o acesso

## Após Solicitar

Aguarde 2 minutos e teste novamente. Se ainda não funcionar, me avise que configuro para usar o Claude 3.5 Haiku.
