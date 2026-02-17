# GitHub Repository Setup Guide

Step-by-step guide to publish this project to GitHub.

## Prerequisites

- GitHub account
- Git installed locally
- GitHub CLI (optional but recommended)

## Option 1: Using GitHub CLI (Recommended)

### 1. Install GitHub CLI

```bash
# Windows (using winget)
winget install GitHub.cli

# Or download from: https://cli.github.com/
```

### 2. Authenticate

```bash
gh auth login
# Follow the prompts to authenticate
```

### 3. Create and Push Repository

```bash
# Navigate to project directory
cd generic-doc-extractor

# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AWS Bedrock Document Extractor"

# Create GitHub repository and push
gh repo create aws-bedrock-document-extractor \
  --public \
  --source=. \
  --description="Serverless document data extraction using AWS Bedrock Claude Opus 4.6" \
  --push

# Done! Repository is now live
```

## Option 2: Using GitHub Web Interface

### 1. Create Repository on GitHub

1. Go to https://github.com/new
2. Repository name: `aws-bedrock-document-extractor`
3. Description: `Serverless document data extraction using AWS Bedrock Claude Opus 4.6`
4. Visibility: **Public**
5. **DO NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

### 2. Push Local Code

```bash
# Navigate to project directory
cd generic-doc-extractor

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AWS Bedrock Document Extractor"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/aws-bedrock-document-extractor.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Post-Setup Tasks

### 1. Add Topics

Go to repository settings and add topics:
- `aws`
- `bedrock`
- `claude`
- `terraform`
- `serverless`
- `document-extraction`
- `ai`
- `machine-learning`
- `python`
- `lambda`

### 2. Configure Repository Settings

#### About Section
- Description: "Serverless document data extraction using AWS Bedrock Claude Opus 4.6"
- Website: Add your deployed website URL
- Topics: Add relevant topics

#### Features
- ✅ Issues
- ✅ Discussions
- ✅ Projects (optional)
- ✅ Wiki (optional)

### 3. Add Architecture Diagram

1. Create diagram using Draw.io (see ARCHITECTURE_DIAGRAM.md)
2. Export as PNG
3. Save as `docs/architecture.png`
4. Commit and push:

```bash
git add docs/architecture.png
git commit -m "docs: add architecture diagram"
git push
```

### 4. Create GitHub Actions Workflow

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to AWS

on:
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Configure AWS Credentials
        uses: aws-actions/configure-aws-credentials@v2
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: us-east-1
      
      - name: Setup Terraform
        uses: hashicorp/setup-terraform@v2
        with:
          terraform_version: 1.5.0
      
      - name: Terraform Init
        run: |
          cd terraform
          terraform init
      
      - name: Terraform Plan
        run: |
          cd terraform
          terraform plan
      
      - name: Terraform Apply
        if: github.ref == 'refs/heads/main'
        run: |
          cd terraform
          terraform apply -auto-approve
```

### 5. Add GitHub Secrets

Go to Settings → Secrets and variables → Actions:

- `AWS_ACCESS_KEY_ID`: Your AWS access key
- `AWS_SECRET_ACCESS_KEY`: Your AWS secret key

### 6. Create Release

```bash
# Tag the release
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0

# Or use GitHub CLI
gh release create v1.0.0 \
  --title "v1.0.0 - Initial Release" \
  --notes "First stable release of AWS Bedrock Document Extractor"
```

### 7. Add README Badges

Add to top of README.md:

```markdown
![License](https://img.shields.io/github/license/YOUR_USERNAME/aws-bedrock-document-extractor)
![Stars](https://img.shields.io/github/stars/YOUR_USERNAME/aws-bedrock-document-extractor)
![Issues](https://img.shields.io/github/issues/YOUR_USERNAME/aws-bedrock-document-extractor)
![Terraform](https://img.shields.io/badge/Terraform-1.0+-purple)
![AWS](https://img.shields.io/badge/AWS-Bedrock-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue)
```

## Repository Structure

Ensure your repository has this structure:

```
aws-bedrock-document-extractor/
├── .github/
│   └── workflows/
│       └── deploy.yml
├── docs/
│   ├── architecture.png
│   └── ARCHITECTURE_DIAGRAM.md
├── examples/
│   ├── test_api.py
│   └── batch_process.py
├── lambda/
│   ├── handler.py
│   ├── config.py
│   └── requirements.txt
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars.example
├── web/
│   ├── app.html
│   ├── app.js
│   └── styles.css
├── .gitignore
├── ARCHITECTURE.md
├── CONTRIBUTING.md
├── DEPLOYMENT.md
├── LICENSE
└── README.md
```

## Maintenance

### Update Repository

```bash
# Make changes
git add .
git commit -m "feat: add new feature"
git push

# Create pull request (if using branches)
gh pr create --title "Add new feature" --body "Description"
```

### Manage Issues

```bash
# Create issue
gh issue create --title "Bug: Something broken" --body "Description"

# List issues
gh issue list

# Close issue
gh issue close 123
```

### Manage Releases

```bash
# Create new release
gh release create v1.1.0 \
  --title "v1.1.0 - New Features" \
  --notes "- Feature 1\n- Feature 2"

# List releases
gh release list
```

## Promotion

### Share on Social Media

- Twitter/X: Share with hashtags #AWS #Bedrock #Serverless
- LinkedIn: Post about the project
- Reddit: r/aws, r/terraform, r/python
- Dev.to: Write a blog post

### Submit to Awesome Lists

- [Awesome AWS](https://github.com/donnemartin/awesome-aws)
- [Awesome Terraform](https://github.com/shuaibiyy/awesome-terraform)
- [Awesome Serverless](https://github.com/anaibol/awesome-serverless)

### Write Blog Post

Topics to cover:
- Why you built it
- Architecture decisions
- Lessons learned
- Cost analysis
- Performance benchmarks

## Support

### Enable Discussions

1. Go to Settings → Features
2. Enable Discussions
3. Create categories:
   - General
   - Q&A
   - Ideas
   - Show and tell

### Create Issue Templates

Create `.github/ISSUE_TEMPLATE/bug_report.md`:

```markdown
---
name: Bug Report
about: Create a report to help us improve
title: '[BUG] '
labels: bug
assignees: ''
---

**Describe the bug**
A clear description of the bug.

**To Reproduce**
Steps to reproduce the behavior.

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- AWS Region:
- Terraform Version:
- Python Version:
```

## Analytics

### Enable GitHub Insights

- Traffic: View visitor stats
- Clones: See clone activity
- Popular content: Most viewed files
- Referrers: Where traffic comes from

### Track Stars

Use [Star History](https://star-history.com/) to track repository growth.

## Checklist

Before making repository public:

- [ ] Remove sensitive data (credentials, API keys)
- [ ] Update README with correct URLs
- [ ] Add LICENSE file
- [ ] Add CONTRIBUTING.md
- [ ] Create .gitignore
- [ ] Add architecture diagram
- [ ] Test deployment from scratch
- [ ] Add repository description
- [ ] Add topics/tags
- [ ] Enable issues and discussions
- [ ] Create initial release
- [ ] Add badges to README

## Done!

Your repository is now live at:
`https://github.com/YOUR_USERNAME/aws-bedrock-document-extractor`

Share it with the world! 🚀
