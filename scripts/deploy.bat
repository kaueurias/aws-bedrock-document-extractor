@echo off
echo Iniciando deploy da solucao...

REM Verifica AWS CLI
aws sts get-caller-identity >nul 2>&1
if errorlevel 1 (
    echo Erro: AWS CLI nao configurado. Execute: aws configure
    exit /b 1
)

echo Credenciais AWS verificadas

cd terraform

echo Inicializando Terraform...
terraform init

echo Validando configuracao...
terraform validate

echo Criando infraestrutura AWS...
terraform apply -auto-approve

echo.
echo Deploy concluido com sucesso!
echo.
echo Para obter a URL da API:
echo   terraform output api_url
echo.

cd ..
