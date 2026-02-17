# Quick Start Guide

Get up and running in 5 minutes!

## Prerequisites

- AWS Account
- AWS CLI configured
- Terraform installed
- Bedrock access enabled

## 5-Minute Setup

### 1. Enable Bedrock (2 minutes)

```bash
# Login to AWS Console
# Go to: Bedrock → Model access
# Request access to: Claude Opus 4.6
# Wait for approval
```

### 2. Clone and Configure (1 minute)

```bash
git clone https://github.com/yourusername/aws-bedrock-document-extractor.git
cd aws-bedrock-document-extractor

# Edit terraform/main.tf - change AWS profile
```

### 3. Deploy (2 minutes)

```bash
cd terraform
terraform init
terraform apply  # Type 'yes' when prompted
```

### 4. Test

```bash
# Get website URL from output
# Open in browser
# Upload a PDF
# See extracted data!
```

## What You Get

- ✅ Web interface for document upload
- ✅ AI-powered data extraction
- ✅ JSON and table output
- ✅ Serverless architecture
- ✅ Pay-per-use pricing

## Cost

~$0.016 per document processed

## Next Steps

- Read [README.md](./README.md) for full documentation
- See [ARCHITECTURE.md](./ARCHITECTURE.md) for technical details
- Check [DEPLOYMENT.md](./DEPLOYMENT.md) for advanced setup

## Troubleshooting

**Bedrock Access Denied**
- Ensure you requested model access in AWS Console

**Terraform Errors**
- Check AWS credentials: `aws sts get-caller-identity`
- Verify region supports Bedrock

**Lambda Timeout**
- Increase timeout in terraform/main.tf

## Support

- Issues: [GitHub Issues](https://github.com/yourusername/aws-bedrock-document-extractor/issues)
- Email: your.email@example.com

---

**Ready to deploy? Run `init-repo.bat` to set up Git!**
