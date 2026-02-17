# 📄 AWS Bedrock Document Extractor

A serverless document data extraction solution powered by AWS Bedrock (Claude Opus 4.6) with automatic infrastructure deployment using Terraform.

![Architecture](./docs/architecture.png)

## 🌟 Features

- **AI-Powered Extraction**: Uses AWS Bedrock Claude Opus 4.6 for intelligent document parsing
- **Multiple Document Types**: Pre-configured templates for invoices, tax forms, receipts, and more
- **Serverless Architecture**: Fully serverless using AWS Lambda, API Gateway, and S3
- **Infrastructure as Code**: Complete Terraform configuration for one-command deployment
- **Web Interface**: Beautiful, responsive web UI for document upload and data visualization
- **Customizable Templates**: Define custom extraction fields via DynamoDB
- **Cost-Effective**: Pay-per-use pricing with no idle costs

## 🏗️ Architecture

The solution uses a serverless architecture on AWS:

- **Frontend**: Static website hosted on S3
- **API**: API Gateway HTTP API with CORS support
- **Processing**: Lambda function (Python 3.12) with Bedrock integration
- **Storage**: S3 for documents and results, DynamoDB for templates
- **AI Model**: AWS Bedrock Claude Opus 4.6

See [ARCHITECTURE.md](./ARCHITECTURE.md) for detailed architecture documentation.

## 📋 Prerequisites

- AWS Account with Bedrock access
- AWS CLI configured with credentials
- Terraform >= 1.0
- Python 3.12+ (for local testing)
- Access to Claude Opus 4.6 model in AWS Bedrock

### Enable AWS Bedrock

1. Go to AWS Console → Bedrock → Model access
2. Request access to `Claude Opus 4.6` model
3. Wait for approval (usually instant)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/aws-bedrock-document-extractor.git
cd aws-bedrock-document-extractor
```

### 2. Configure AWS Profile

Edit `terraform/main.tf` and update the AWS profile:

```hcl
provider "aws" {
  region  = var.aws_region
  profile = "your-aws-profile"  # Change this
}
```

### 3. Deploy Infrastructure

```bash
cd terraform
terraform init
terraform apply
```

The deployment will output:
- API URL
- Website URL
- S3 bucket names
- CloudWatch log group

### 4. Access the Web Interface

Open the `website_url` from Terraform outputs in your browser.

## 📖 Usage

### Web Interface

1. Open the website URL
2. Select document type (Invoice, Tax Form, Receipt, etc.)
3. Upload a PDF file (max 5MB)
4. View extracted data in JSON and table format

### API Usage

```bash
# Convert PDF to base64
base64_pdf=$(base64 -w 0 document.pdf)

# Call API
curl -X POST "https://your-api-url/extract?type=invoice" \
  -H "Content-Type: text/plain" \
  -d "$base64_pdf"
```

### Python Example

```python
import requests
import base64

# Read and encode PDF
with open('document.pdf', 'rb') as f:
    pdf_base64 = base64.b64encode(f.read()).decode()

# Call API
response = requests.post(
    'https://your-api-url/extract?type=invoice',
    headers={'Content-Type': 'text/plain'},
    data=pdf_base64
)

data = response.json()
print(data['data'])
```

## 🎯 Supported Document Types

### Pre-configured Templates

- **Invoice** (`invoice`): Invoice number, amounts, dates, vendor info
- **Tax Form** (`tax_form`): Tax ID, amounts, payment info
- **Receipt** (`receipt`): Items, total, merchant, date
- **Contract** (`contract`): Parties, terms, dates, values

### Custom Templates

Add custom templates to DynamoDB:

```python
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('doc-extractor-templates')

table.put_item(Item={
    'document_type': 'custom_doc',
    'fields': ['field1', 'field2', 'field3'],
    'validation': {
        'field1': 'numeric',
        'field2': 'date'
    }
})
```

## 🔧 Configuration

### Environment Variables (Lambda)

- `MODEL_ID`: Bedrock model ID (default: `us.anthropic.claude-opus-4-6-v1:0`)
- `TEMPLATES_TABLE`: DynamoDB table name
- `BUCKET_NAME`: S3 bucket for storage
- `REGION`: AWS region

### Terraform Variables

Edit `terraform/terraform.tfvars`:

```hcl
aws_region        = "us-east-1"
project_name      = "doc-extractor"
bedrock_model_id  = "us.anthropic.claude-opus-4-6-v1:0"
```

## 📊 Monitoring

### CloudWatch Logs

```bash
# View real-time logs
aws logs tail /aws/lambda/doc-extractor-extractor --follow

# View recent errors
aws logs filter-pattern /aws/lambda/doc-extractor-extractor --filter-pattern "ERROR"
```

### Metrics

Monitor in AWS Console:
- Lambda invocations and errors
- API Gateway requests and latency
- Bedrock API calls and costs

## 💰 Cost Estimation

Approximate costs for 1,000 documents/month:

- **Lambda**: ~$0.20 (512MB, 30s avg)
- **API Gateway**: ~$1.00
- **Bedrock**: ~$15.00 (Claude Opus 4.6)
- **S3**: ~$0.10
- **DynamoDB**: ~$0.25

**Total**: ~$16.55/month for 1,000 documents

## 🛡️ Security

- API Gateway with CORS configured
- Lambda with least-privilege IAM roles
- S3 buckets with versioning enabled
- No hardcoded credentials
- CloudWatch logging for audit trail

## 🧪 Testing

### Local Testing

```bash
cd examples
python test_api.py https://your-api-url document.pdf invoice
```

### Unit Tests

```bash
cd lambda
python -m pytest tests/
```

## 🔄 CI/CD

GitHub Actions workflow included for automated deployment:

```yaml
# .github/workflows/deploy.yml
name: Deploy to AWS
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Configure AWS
        uses: aws-actions/configure-aws-credentials@v1
      - name: Terraform Apply
        run: |
          cd terraform
          terraform init
          terraform apply -auto-approve
```

## 📚 Documentation

- [Architecture Details](./ARCHITECTURE.md)
- [API Reference](./docs/API.md)
- [Deployment Guide](./docs/DEPLOYMENT.md)
- [Troubleshooting](./docs/TROUBLESHOOTING.md)
- [Contributing](./CONTRIBUTING.md)

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](./CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see [LICENSE](./LICENSE) file for details.

## 🙏 Acknowledgments

- AWS Bedrock team for Claude Opus 4.6 access
- Anthropic for Claude AI model
- Terraform community for IaC best practices

## 📧 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/aws-bedrock-document-extractor/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/aws-bedrock-document-extractor/discussions)
- **Email**: your.email@example.com

## 🗺️ Roadmap

- [ ] Support for larger files (>5MB) via S3 presigned URLs
- [ ] Multi-page document processing
- [ ] Batch processing API
- [ ] Additional document types
- [ ] OCR for scanned documents
- [ ] Multi-language support
- [ ] Export to CSV/Excel

---

**Made with ❤️ using AWS Bedrock and Terraform**
