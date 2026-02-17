#!/bin/bash
set -e

echo "🗑️  Destruindo infraestrutura..."

cd terraform
terraform destroy -auto-approve

echo "✅ Infraestrutura removida com sucesso!"
