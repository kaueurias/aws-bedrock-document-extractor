# Deployment Guide

Complete guide for deploying the AWS Bedrock Document Extractor.

## Prerequisites

### Required Tools

- **AWS CLI** >= 2.0
- **Terraform** >= 1.0
- **Python** >= 3.12
- **Git**

### AWS Requirements

- AWS Account with admin access
- AWS Bedrock access enabled
- Claude Opus 4.6 model access approved

## Step-by-Step Deployment

### 1. Enable AWS Bedrock

```bash
# Login to AWS Console
# Navigate to: Bedrock → Model access
# Request access to: Claude Opus 4.6
# Wait for approval (usually instant)
```

### 2. Configure AWS CLI

```bash
# Configure AWS credentials
aws configure --profile your-profile

# Test access
aws sts get-caller-identity --profile your-profile
```

### 3. Clone Repository

```bash
git clone https://github.com/yourusername/aws-bedrock-document-extractor.git
cd aws-bedrock-document-extractor
```

### 4. Configure Terraform

Edit `terraform/main.tf`:

```hcl
provider "aws" {
  region  = "us-east-1"  # Change if needed
  profile = "your-profile"  # Your AWS profile
}
```

Create `terraform/terraform.tfvars`:

```hcl
aws_region       = "us-east-1"
project_name     = "doc-extractor"
bedrock_model_id = "us.anthropic.claude-opus-4-6-v1:0"
```

### 5. Deploy Infrastructure

```bash
cd terraform

# Initialize Terraform
terraform init

# Review plan
terraform plan

# Deploy
terraform apply

# Save outputs
terraform output > ../deployment-info.txt
```

### 6. Test Deployment

```bash
# Get website URL
WEBSITE_URL=$(terraform output -raw website_url)

# Open in browser
echo "Open: $WEBSITE_URL"

# Or test via API
API_URL=$(terraform output -raw api_url)
curl -X POST "$API_URL/extract?type=invoice" \
  -H "Content-Type: text/plain" \
  -d "$(base64 test.pdf)"
```

## Post-Deployment

### Verify Components

```bash
# Check Lambda function
aws lambda get-function --function-name doc-extractor-extractor

# Check API Gateway
aws apigatewayv2 get-apis

# Check S3 buckets
aws s3 ls | grep doc-extractor

# Check DynamoDB table
aws dynamodb describe-table --table-name doc-extractor-templates
```

### View Logs

```bash
# Real-time logs
aws logs tail /aws/lambda/doc-extractor-extractor --follow

# Recent errors
aws logs filter-pattern /aws/lambda/doc-extractor-extractor \
  --filter-pattern "ERROR" \
  --start-time $(date -u -d '1 hour ago' +%s)000
```

### Add Custom Templates

```python
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

# Add custom template
table.put_item(Item={
    'document_type': 'purchase_order',
    'fields': ['po_number', 'vendor', 'total', 'date', 'items'],
    'validation': {
        'total': 'numeric',
        'date': 'date'
    }
})
```

## Updating Deployment

### Update Lambda Code

```bash
cd terraform
terraform taint aws_lambda_function.extractor
terraform apply
```

### Update Frontend

```bash
cd terraform
terraform taint aws_s3_object.app_js
terraform taint aws_s3_object.app_html
terraform apply
```

### Update All

```bash
cd terraform
terraform apply -auto-approve
```

## Troubleshooting

### Lambda Timeout

Increase timeout in `terraform/main.tf`:

```hcl
resource "aws_lambda_function" "extractor" {
  timeout = 120  # Increase from 60
}
```

### Bedrock Access Denied

```bash
# Check model access
aws bedrock list-foundation-models --region us-east-1

# Request access via console
# Bedrock → Model access → Request access
```

### CORS Issues

Verify CORS in `terraform/main.tf`:

```hcl
cors_configuration {
  allow_origins = ["*"]
  allow_methods = ["POST", "GET", "OPTIONS"]
  allow_headers = ["*"]
}
```

### Large Files Failing

Current limit is 5MB. For larger files, implement S3 presigned URLs (see roadmap).

## Monitoring

### CloudWatch Dashboard

```bash
# Create dashboard
aws cloudwatch put-dashboard \
  --dashboard-name doc-extractor \
  --dashboard-body file://dashboard.json
```

### Alarms

```bash
# Create error alarm
aws cloudwatch put-metric-alarm \
  --alarm-name doc-extractor-errors \
  --alarm-description "Lambda errors > 5%" \
  --metric-name Errors \
  --namespace AWS/Lambda \
  --statistic Average \
  --period 300 \
  --threshold 5 \
  --comparison-operator GreaterThanThreshold
```

## Cost Optimization

### Enable S3 Lifecycle

```hcl
resource "aws_s3_bucket_lifecycle_configuration" "documents" {
  bucket = aws_s3_bucket.documents.id

  rule {
    id     = "delete-old-documents"
    status = "Enabled"

    expiration {
      days = 30
    }
  }
}
```

### Lambda Reserved Concurrency

```hcl
resource "aws_lambda_function" "extractor" {
  reserved_concurrent_executions = 10
}
```

## Backup and Recovery

### Backup Terraform State

```bash
# Backup state
aws s3 cp terraform.tfstate s3://backup-bucket/terraform-state/

# Enable versioning
aws s3api put-bucket-versioning \
  --bucket backup-bucket \
  --versioning-configuration Status=Enabled
```

### Disaster Recovery

```bash
# Export DynamoDB table
aws dynamodb export-table-to-point-in-time \
  --table-arn arn:aws:dynamodb:region:account:table/doc-extractor-templates \
  --s3-bucket backup-bucket

# Restore from backup
terraform import aws_dynamodb_table.templates doc-extractor-templates
```

## Cleanup

### Destroy Infrastructure

```bash
cd terraform

# Preview destruction
terraform plan -destroy

# Destroy all resources
terraform destroy

# Confirm deletion
# Type: yes
```

### Manual Cleanup

```bash
# Delete S3 buckets (if not empty)
aws s3 rm s3://doc-extractor-bucket --recursive
aws s3 rb s3://doc-extractor-bucket

# Delete CloudWatch logs
aws logs delete-log-group \
  --log-group-name /aws/lambda/doc-extractor-extractor
```

## Multi-Region Deployment

### Deploy to Multiple Regions

```bash
# Deploy to us-east-1
cd terraform
terraform workspace new us-east-1
terraform apply -var="aws_region=us-east-1"

# Deploy to eu-west-1
terraform workspace new eu-west-1
terraform apply -var="aws_region=eu-west-1"
```

## CI/CD Integration

### GitHub Actions

See `.github/workflows/deploy.yml` for automated deployment.

### Manual Trigger

```bash
# Trigger deployment
gh workflow run deploy.yml
```

## Security Hardening

### Enable Encryption

```hcl
resource "aws_s3_bucket_server_side_encryption_configuration" "documents" {
  bucket = aws_s3_bucket.documents.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}
```

### Enable Access Logging

```hcl
resource "aws_s3_bucket_logging" "documents" {
  bucket = aws_s3_bucket.documents.id

  target_bucket = aws_s3_bucket.logs.id
  target_prefix = "access-logs/"
}
```

## Support

For deployment issues:
- Check [Troubleshooting Guide](./docs/TROUBLESHOOTING.md)
- Open [GitHub Issue](https://github.com/yourusername/aws-bedrock-document-extractor/issues)
- Contact: your.email@example.com
