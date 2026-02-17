# Architecture Diagram

## ASCII Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    AWS Bedrock Document Extractor                            │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────┐         ┌──────────┐         ┌──────────┐         ┌──────────┐
│          │         │          │         │          │         │          │
│   User   │────────▶│ S3 Web   │────────▶│   API    │────────▶│  Lambda  │
│          │  Upload │  Static  │  POST   │ Gateway  │ Invoke  │ Function │
│          │   PDF   │ Website  │/extract │HTTP API  │         │Python3.12│
└──────────┘         └──────────┘         └──────────┘         └────┬─────┘
                                                                      │
                                                                      │
                     ┌────────────────────────────────────────────────┤
                     │                                                │
                     ▼                                                ▼
              ┌──────────┐                                     ┌──────────┐
              │          │                                     │          │
              │DynamoDB  │◀────── Get Template ───────────────│  Bedrock │
              │Templates │                                     │ Claude   │
              │          │                                     │ Opus 4.6 │
              └──────────┘                                     └──────────┘
                     ▲                                                │
                     │                                                │
                     │                                                ▼
              ┌──────────┐                                     ┌──────────┐
              │          │                                     │          │
              │CloudWatch│◀────── Logs & Metrics ─────────────│    S3    │
              │          │                                     │Documents │
              └──────────┘                                     └──────────┘

Legend:
────▶  Data Flow
◀────  Supporting Operations
```

## Component Details

### 1. User Layer
- **User**: End user accessing the web interface
- **Action**: Uploads PDF document (max 5MB)

### 2. Frontend Layer
- **S3 Static Website**: Hosts HTML/CSS/JavaScript
- **Features**: PDF preview, file validation, result display
- **URL**: http://bucket-name.s3-website-region.amazonaws.com

### 3. API Layer
- **API Gateway HTTP API**: RESTful endpoint
- **Routes**: 
  - POST /extract (document processing)
  - OPTIONS /extract (CORS preflight)
- **CORS**: Enabled for cross-origin requests

### 4. Processing Layer
- **Lambda Function**: 
  - Runtime: Python 3.12
  - Memory: 512 MB
  - Timeout: 60 seconds
- **Responsibilities**:
  1. Validate PDF format
  2. Fetch extraction template
  3. Build AI prompt
  4. Call Bedrock API
  5. Parse response
  6. Store results

### 5. AI Layer
- **AWS Bedrock**: Managed AI service
- **Model**: Claude Opus 4.6
- **API**: Converse API with native PDF support
- **Output**: Structured JSON data

### 6. Storage Layer
- **DynamoDB**: Template storage
  - Table: doc-extractor-templates
  - Key: document_type
  - Billing: On-demand
  
- **S3 Bucket**: Document storage
  - Path: /processed/{type}/{timestamp}.json
  - Versioning: Enabled
  - Encryption: SSE-S3

### 7. Monitoring Layer
- **CloudWatch Logs**: Application logs
- **CloudWatch Metrics**: Performance metrics
- **Retention**: 7 days (configurable)

## Data Flow Sequence

```
1. User uploads PDF via web interface
   ↓
2. JavaScript converts PDF to base64
   ↓
3. POST request to API Gateway (/extract?type=invoice)
   ↓
4. API Gateway invokes Lambda function
   ↓
5. Lambda validates PDF format (%PDF header)
   ↓
6. Lambda fetches template from DynamoDB
   ↓
7. Lambda builds dynamic prompt with fields
   ↓
8. Lambda calls Bedrock Converse API
   ↓
9. Bedrock processes PDF with Claude Opus 4.6
   ↓
10. Claude returns structured JSON
    ↓
11. Lambda parses and validates JSON
    ↓
12. Lambda stores result in S3
    ↓
13. Lambda returns data to API Gateway
    ↓
14. API Gateway returns to client
    ↓
15. Web UI displays extracted data
```

## Security Flow

```
┌─────────────────────────────────────────────────────────────┐
│                      Security Layers                         │
└─────────────────────────────────────────────────────────────┘

User ──HTTPS──▶ S3 Website ──HTTPS──▶ API Gateway
                                            │
                                            │ IAM Role
                                            ▼
                                        Lambda
                                            │
                    ┌───────────────────────┼───────────────────┐
                    │                       │                   │
                IAM Policy              IAM Policy          IAM Policy
                    │                       │                   │
                    ▼                       ▼                   ▼
                DynamoDB                Bedrock                S3
```

## Draw.io Instructions

To create the architecture diagram in Draw.io:

1. **Open Draw.io**: Go to https://app.diagrams.net/
2. **Create New Diagram**: Select "Blank Diagram"
3. **Add AWS Icons**:
   - Click "More Shapes" → Search "AWS"
   - Enable "AWS Architecture 2021"
4. **Add Components**:
   - User icon (from General shapes)
   - S3 icon (Storage category)
   - API Gateway icon (App Integration)
   - Lambda icon (Compute)
   - Bedrock icon (Machine Learning)
   - DynamoDB icon (Database)
   - CloudWatch icon (Management & Governance)
5. **Connect Components**:
   - Use arrows to show data flow
   - Use dashed lines for supporting operations
6. **Add Labels**:
   - Label each arrow with step number and action
   - Add component names below icons
7. **Add Legend**:
   - Create a box with legend information
   - Explain solid vs dashed lines
8. **Export**:
   - File → Export as → PNG
   - Save as `architecture.png`
   - Place in `/docs` folder

## Alternative: Mermaid Diagram

```mermaid
graph LR
    A[User] -->|1. Upload PDF| B[S3 Website]
    B -->|2. POST /extract| C[API Gateway]
    C -->|3. Invoke| D[Lambda]
    D -->|4. Extract| E[Bedrock Claude]
    D -.->|Get Template| F[DynamoDB]
    D -.->|Store Results| G[S3 Storage]
    D -.->|Logs| H[CloudWatch]
    E -->|5. Return JSON| D
    
    style A fill:#232F3D
    style B fill:#277116
    style C fill:#5A30B5
    style D fill:#D05C17
    style E fill:#116D5B
    style F fill:#3334B9
    style G fill:#277116
    style H fill:#BC1356
```

## Cost Flow

```
User Request
    ↓
API Gateway: $0.001 per request
    ↓
Lambda: $0.0000166667 per GB-second
    ↓
Bedrock: ~$0.015 per request (Claude Opus)
    ↓
S3: $0.023 per GB storage
    ↓
DynamoDB: $0.25 per million reads

Total per document: ~$0.016
```
