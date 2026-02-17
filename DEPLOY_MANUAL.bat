@echo off
echo ========================================
echo Deploy na Conta Estudo_Kaue
echo ========================================
echo.

REM Define o perfil AWS
set AWS_PROFILE=Estudo_Kaue

echo 1. Verificando credenciais AWS...
aws sts get-caller-identity
if errorlevel 1 (
    echo.
    echo Erro: Credenciais nao configuradas!
    echo.
    echo Execute um dos comandos:
    echo   aws sso login --profile Estudo_Kaue
    echo   ou
    echo   aws configure --profile Estudo_Kaue
    echo.
    pause
    exit /b 1
)

echo.
echo 2. Verificando acesso ao Bedrock...
aws bedrock list-foundation-models --region us-east-1 --query "modelSummaries[?contains(modelId, 'claude')].modelId" --output text
if errorlevel 1 (
    echo.
    echo Aviso: Verifique se tem acesso aos modelos Claude no Bedrock
    echo Acesse: https://console.aws.amazon.com/bedrock/
    echo.
)

echo.
echo 3. Iniciando deploy do Terraform...
cd terraform

echo.
echo 3.1. Inicializando Terraform...
terraform init
if errorlevel 1 (
    echo Erro ao inicializar Terraform
    pause
    exit /b 1
)

echo.
echo 3.2. Validando configuracao...
terraform validate
if errorlevel 1 (
    echo Erro na validacao
    pause
    exit /b 1
)

echo.
echo 3.3. Aplicando infraestrutura (isso pode levar 3-5 minutos)...
terraform apply -auto-approve
if errorlevel 1 (
    echo Erro no deploy
    pause
    exit /b 1
)

echo.
echo ========================================
echo Deploy concluido com sucesso!
echo ========================================
echo.

echo Obtendo informacoes da infraestrutura...
echo.
echo API URL:
terraform output -raw api_url
echo.
echo.
echo Website URL:
terraform output -raw website_url
echo.
echo.
echo S3 Bucket:
terraform output -raw s3_bucket
echo.
echo.
echo DynamoDB Table:
terraform output -raw dynamodb_table
echo.
echo.

echo ========================================
echo Proximo passo:
echo   Acesse a Website URL no navegador!
echo ========================================
echo.

cd ..
pause
