# Outputs para facilitar uso da infraestrutura

output "api_url" {
  value       = aws_apigatewayv2_api.api.api_endpoint
  description = "URL da API para extração de documentos"
}

output "api_id" {
  value       = aws_apigatewayv2_api.api.id
  description = "ID da API Gateway"
}

output "lambda_function_name" {
  value       = aws_lambda_function.extractor.function_name
  description = "Nome da função Lambda"
}

output "lambda_function_arn" {
  value       = aws_lambda_function.extractor.arn
  description = "ARN da função Lambda"
}

output "s3_bucket" {
  value       = aws_s3_bucket.documents.id
  description = "Nome do bucket S3 para armazenamento"
}

output "s3_bucket_arn" {
  value       = aws_s3_bucket.documents.arn
  description = "ARN do bucket S3"
}

output "dynamodb_table" {
  value       = aws_dynamodb_table.templates.name
  description = "Nome da tabela DynamoDB de templates"
}

output "dynamodb_table_arn" {
  value       = aws_dynamodb_table.templates.arn
  description = "ARN da tabela DynamoDB"
}

output "cloudwatch_log_group" {
  value       = "/aws/lambda/${aws_lambda_function.extractor.function_name}"
  description = "CloudWatch Log Group da Lambda"
}

output "region" {
  value       = var.aws_region
  description = "Região AWS onde a infraestrutura foi criada"
}

# Output formatado para fácil uso
output "quick_test_command" {
  value = <<-EOT
  
  🚀 Teste rápido:
  
  python examples/test_api.py ${aws_apigatewayv2_api.api.api_endpoint} seu_documento.pdf boleto
  
  ou
  
  curl -X POST "${aws_apigatewayv2_api.api.api_endpoint}/extract?type=boleto" \
    -H "Content-Type: application/pdf" \
    --data-binary @seu_documento.pdf
  
  EOT
  description = "Comando para teste rápido"
}

output "monitoring_commands" {
  value = <<-EOT
  
  📊 Monitoramento:
  
  # Ver logs em tempo real
  aws logs tail /aws/lambda/${aws_lambda_function.extractor.function_name} --follow
  
  # Ver métricas
  aws cloudwatch get-metric-statistics \
    --namespace AWS/Lambda \
    --metric-name Invocations \
    --dimensions Name=FunctionName,Value=${aws_lambda_function.extractor.function_name} \
    --start-time $(date -u -d '1 hour ago' +%Y-%m-%dT%H:%M:%S) \
    --end-time $(date -u +%Y-%m-%dT%H:%M:%S) \
    --period 300 \
    --statistics Sum
  
  EOT
  description = "Comandos para monitoramento"
}
