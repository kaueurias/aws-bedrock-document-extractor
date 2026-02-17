variable "aws_region" {
  description = "Região AWS para deploy"
  type        = string
  default     = "us-east-1"
}

variable "project_name" {
  description = "Nome do projeto (usado como prefixo)"
  type        = string
  default     = "doc-extractor"
}

variable "bedrock_model_id" {
  description = "ID do modelo Bedrock"
  type        = string
  default     = "us.anthropic.claude-opus-4-6-v1"
}
