@echo off
echo Testando infraestrutura...

cd terraform

REM Obtem outputs
for /f "delims=" %%i in ('terraform output -raw api_url') do set API_URL=%%i
for /f "delims=" %%i in ('terraform output -raw lambda_function_name') do set LAMBDA_NAME=%%i
for /f "delims=" %%i in ('terraform output -raw s3_bucket') do set S3_BUCKET=%%i
for /f "delims=" %%i in ('terraform output -raw dynamodb_table') do set DYNAMODB_TABLE=%%i

echo.
echo Recursos criados:
echo    API URL: %API_URL%
echo    Lambda: %LAMBDA_NAME%
echo    S3: %S3_BUCKET%
echo    DynamoDB: %DYNAMODB_TABLE%
echo.

echo Testando Lambda...
aws lambda get-function --function-name %LAMBDA_NAME% >nul 2>&1
if errorlevel 1 (
    echo    Erro: Lambda nao encontrada
    exit /b 1
) else (
    echo    OK: Lambda esta ativa
)

echo Testando S3...
aws s3 ls s3://%S3_BUCKET% >nul 2>&1
if errorlevel 1 (
    echo    Erro: Bucket S3 nao acessivel
    exit /b 1
) else (
    echo    OK: Bucket S3 acessivel
)

echo Testando DynamoDB...
aws dynamodb describe-table --table-name %DYNAMODB_TABLE% >nul 2>&1
if errorlevel 1 (
    echo    Erro: Tabela DynamoDB nao encontrada
    exit /b 1
) else (
    echo    OK: Tabela DynamoDB existe
)

echo.
echo Todos os testes passaram!
echo.
echo Proximo passo: Testar com um documento real
echo    python ..\examples\test_api.py %API_URL% seu_documento.pdf boleto

cd ..
