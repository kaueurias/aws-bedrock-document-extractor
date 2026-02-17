# 🏗️ Architecture Documentation

## Overview

The AWS Bedrock Document Extractor is a serverless solution that leverages AWS managed services to provide intelligent document data extraction capabilities.

## Architecture Diagram

![Architecture Diagram](./docs/architecture.png)

## Components

### 1. Frontend Layer

**S3 Static Website**
- Hosts the web application (HTML, CSS, JavaScript)
- Configured for static website hosting
- Public read access via bucket policy
- CloudFront can be added for CDN (optional)

**Web Application**
- Single-page application (SPA)
- PDF preview functionality
- Real-time extraction results
- Responsive design for mobile/desktop

### 2. API Layer

**API Gateway HTTP API**
- RESTful API endpoint
- CORS enabled for cross-origin requests
- Routes:
  - `POST /extract` - Document extraction
  - `OPTIONS /extract` - CORS preflight
- Payload limit: 10MB
- Integration: AWS Lambda (Proxy)

### 3. Processing Layer

**AWS Lambda Function**
- Runtime: Python 3.12
- Memory: 512 MB
- Timeout: 60 seconds
- Handler: `handler.lambda_handler`

**Function Responsibilities:**
1. Receive base64-encoded PDF
2. Validate PDF format
3. Load extraction template from DynamoDB
4. Build dynamic prompt
5. Call AWS Bedrock API
6. Parse and validate response
7. Store results in S3
8. Return extracted data

### 4. AI Layer

**AWS Bedrock**
- Model: Claude Opus 4.6 (`us.anthropic.claude-opus-4-6-v1:0`)
- API: Converse API
- Features:
  - Native PDF processing
  - Structured output (JSON)
  - High accuracy extraction
  - Context understanding

**Prompt Engineering**
- Dynamic prompt generation based on document type
- Field-specific validation rules
- JSON-only output constraint
- Template-driven extraction

### 5. Storage Layer

**S3 Bucket (Documents)**
- Stores processed documents
- Versioning enabled
- Lifecycle policies for cost optimization
- Structure:
  ```
  /processed/{document_type}/{timestamp}.json
  /uploads/{document_type}/{timestamp}.pdf (future)
  ```

**DynamoDB Table (Templates)**
- Table: `doc-extractor-templates`
- Primary Key: `document_type` (String)
- Attributes:
  - `fields`: List of fields to extract
  - `validation`: Field validation rules
- Billing: Pay-per-request

### 6. Monitoring Layer

**CloudWatch Logs**
- Log Group: `/aws/lambda/doc-extractor-extractor`
- Retention: 7 days (configurable)
- Logs include:
  - Request/response details
  - Errors and stack traces
  - Performance metrics

**CloudWatch Metrics**
- Lambda invocations
- Error rates
- Duration
- Concurrent executions
- Bedrock API calls

## Data Flow

### Extraction Flow

```
1. User uploads PDF via Web UI
   ↓
2. JavaScript converts PDF to base64
   ↓
3. POST request to API Gateway
   ↓
4. API Gateway invokes Lambda
   ↓
5. Lambda validates PDF
   ↓
6. Lambda fetches template from DynamoDB
   ↓
7. Lambda builds prompt
   ↓
8. Lambda calls Bedrock API
   ↓
9. Bedrock processes PDF with Claude
   ↓
10. Lambda parses JSON response
    ↓
11. Lambda stores result in S3
    ↓
12. Lambda returns data to API Gateway
    ↓
13. API Gateway returns to client
    ↓
14. Web UI displays extracted data
```

### Error Handling Flow

```
Error occurs at any step
   ↓
Lambda catches exception
   ↓
Logs error to CloudWatch
   ↓
Returns 500 with error message
   ↓
Web UI displays error to user
```

## Security Architecture

### IAM Roles and Policies

**Lambda Execution Role**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents"
      ],
      "Resource": "arn:aws:logs:*:*:*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel"
      ],
      "Resource": "arn:aws:bedrock:*:*:*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject"
      ],
      "Resource": "arn:aws:s3:::bucket-name/*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "dynamodb:GetItem",
        "dynamodb:Query"
      ],
      "Resource": "arn:aws:dynamodb:*:*:table/templates"
    }
  ]
}
```

### Network Security

- API Gateway: Public endpoint with CORS
- Lambda: VPC not required (uses AWS service endpoints)
- S3: Public read for website, private for documents
- DynamoDB: Private, accessed via IAM

### Data Security

- Data in transit: HTTPS/TLS 1.2+
- Data at rest: S3 server-side encryption (SSE-S3)
- No PII stored permanently
- Audit trail via CloudWatch Logs

## Scalability

### Horizontal Scaling

- **Lambda**: Auto-scales to 1000 concurrent executions (default)
- **API Gateway**: Handles 10,000 requests/second
- **DynamoDB**: Auto-scales with on-demand billing
- **S3**: Unlimited storage and throughput

### Performance Optimization

- Lambda memory: 512MB (optimal for PDF processing)
- Lambda timeout: 60s (sufficient for most documents)
- API Gateway timeout: 30s (Lambda handles longer)
- Bedrock: Async processing for large documents

### Cost Optimization

- Lambda: Right-sized memory allocation
- DynamoDB: On-demand billing (no idle costs)
- S3: Lifecycle policies for old documents
- Bedrock: Efficient prompt design

## Disaster Recovery

### Backup Strategy

- **S3**: Versioning enabled
- **DynamoDB**: Point-in-time recovery (optional)
- **Lambda**: Code in version control
- **Infrastructure**: Terraform state in S3

### Recovery Procedures

1. **Lambda failure**: Automatic retry by API Gateway
2. **Bedrock throttling**: Exponential backoff
3. **S3 unavailability**: Graceful degradation
4. **Complete region failure**: Deploy to another region

## Monitoring and Alerting

### Key Metrics

- Lambda error rate > 5%
- Lambda duration > 50s
- API Gateway 5xx errors
- Bedrock throttling events
- S3 storage growth

### Alerting Strategy

```
CloudWatch Alarm → SNS Topic → Email/Slack
```

### Dashboards

- Lambda performance dashboard
- API Gateway request dashboard
- Cost monitoring dashboard
- Bedrock usage dashboard

## Future Enhancements

### Phase 2: Large File Support

```
User uploads large PDF
   ↓
Frontend requests presigned URL
   ↓
Frontend uploads directly to S3
   ↓
Frontend triggers Lambda via API
   ↓
Lambda processes from S3
```

### Phase 3: Batch Processing

```
User uploads multiple PDFs to S3
   ↓
S3 event triggers Lambda
   ↓
Lambda processes batch
   ↓
Results stored in S3
   ↓
User notified via SNS/Email
```

### Phase 4: Real-time Processing

```
API Gateway WebSocket
   ↓
Lambda streams results
   ↓
Frontend updates in real-time
```

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Frontend | HTML/CSS/JavaScript | ES6+ |
| API | AWS API Gateway | HTTP API |
| Compute | AWS Lambda | Python 3.12 |
| AI | AWS Bedrock | Claude Opus 4.6 |
| Storage | AWS S3 | - |
| Database | AWS DynamoDB | - |
| IaC | Terraform | >= 1.0 |
| Monitoring | CloudWatch | - |

## Compliance

- **GDPR**: No PII stored permanently
- **SOC 2**: AWS services are SOC 2 compliant
- **HIPAA**: Can be configured for HIPAA compliance
- **PCI DSS**: Not applicable (no payment data)

## References

- [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)
- [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [Terraform AWS Provider](https://registry.terraform.io/providers/hashicorp/aws/latest/docs)
- [API Gateway HTTP API](https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api.html)
