# How to Create the Architecture Diagram

## Using Draw.io (Recommended)

### Step 1: Open Draw.io

Go to https://app.diagrams.net/

### Step 2: Create New Diagram

1. Click "Create New Diagram"
2. Select "Blank Diagram"
3. Name it "AWS Bedrock Document Extractor Architecture"
4. Click "Create"

### Step 3: Enable AWS Icons

1. Click "More Shapes" (bottom left)
2. Search for "AWS"
3. Enable "AWS Architecture 2021"
4. Click "Apply"

### Step 4: Add Components

Drag and drop these AWS icons onto the canvas:

#### From AWS Architecture 2021:

1. **User** (from General shapes)
   - Position: Far left
   - Label: "User"

2. **S3** (from Storage)
   - Position: Left-center
   - Label: "S3 Static Website\n(Frontend)"
   - Color: Green

3. **API Gateway** (from App Integration)
   - Position: Center
   - Label: "API Gateway\nHTTP API"
   - Color: Purple

4. **Lambda** (from Compute)
   - Position: Right-center
   - Label: "Lambda Function\nPython 3.12"
   - Color: Orange

5. **Bedrock** (from Machine Learning)
   - Position: Far right
   - Label: "AWS Bedrock\nClaude Opus 4.6"
   - Color: Teal

6. **DynamoDB** (from Database)
   - Position: Bottom-center
   - Label: "DynamoDB\nTemplates"
   - Color: Blue

7. **S3** (from Storage)
   - Position: Bottom-right
   - Label: "S3 Bucket\nDocuments"
   - Color: Green

8. **CloudWatch** (from Management & Governance)
   - Position: Bottom-left
   - Label: "CloudWatch\nLogs & Metrics"
   - Color: Pink

### Step 5: Connect Components

Add arrows between components:

1. **User → S3 Website**
   - Style: Solid arrow
   - Label: "1. Upload PDF"

2. **S3 Website → API Gateway**
   - Style: Solid arrow
   - Label: "2. POST /extract"

3. **API Gateway → Lambda**
   - Style: Solid arrow
   - Label: "3. Invoke"

4. **Lambda → Bedrock**
   - Style: Solid arrow
   - Label: "4. Extract Data"

5. **Bedrock → Lambda**
   - Style: Solid arrow (return)
   - Label: "5. Return JSON"

6. **Lambda → DynamoDB**
   - Style: Dashed arrow
   - Label: "Get Template"

7. **Lambda → S3 Storage**
   - Style: Dashed arrow
   - Label: "Store Results"

8. **Lambda → CloudWatch**
   - Style: Dashed arrow
   - Label: "Logs"

### Step 6: Add Legend

Create a box in the bottom-left:

```
Legend:
────▶  Data Flow
- - -▶  Supporting Operations
Max File Size: 5MB
Processing Time: ~10-30 seconds
```

### Step 7: Add Title

Add text at the top:
```
AWS Bedrock Document Extractor - Architecture
```

### Step 8: Style the Diagram

1. Select all components
2. Set font: Arial, 11pt
3. Align components horizontally
4. Distribute evenly
5. Add background color (light gray)

### Step 9: Export

1. File → Export as → PNG
2. Settings:
   - Zoom: 100%
   - Border Width: 10
   - Transparent Background: No
3. Click "Export"
4. Save as `architecture.png`

### Step 10: Add to Repository

```bash
# Copy to docs folder
cp architecture.png docs/

# Commit
git add docs/architecture.png
git commit -m "docs: add architecture diagram"
git push
```

## Alternative: Using Mermaid

If you prefer code-based diagrams, use Mermaid:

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

Add this to README.md and GitHub will render it automatically!

## Alternative: Using Lucidchart

1. Go to https://www.lucidchart.com/
2. Create free account
3. Use AWS Architecture template
4. Follow similar steps as Draw.io
5. Export as PNG

## Alternative: Using CloudCraft

For 3D AWS diagrams:

1. Go to https://www.cloudcraft.co/
2. Create free account
3. Drag AWS components
4. Auto-generates architecture
5. Export as PNG

## Tips

- Use consistent colors for AWS services
- Keep labels clear and concise
- Show data flow direction clearly
- Use dashed lines for supporting operations
- Add legend for clarity
- Export in high resolution (300 DPI)
- Use white or light background

## Example Layouts

### Horizontal Flow (Recommended)
```
User → Frontend → API → Lambda → AI
                         ↓
                    Storage/DB
```

### Vertical Flow
```
        User
          ↓
      Frontend
          ↓
        API
          ↓
       Lambda
       ↙  ↓  ↘
    DB  AI  Storage
```

### Layered Architecture
```
┌─────────────────────┐
│   Presentation      │  User, Frontend
├─────────────────────┤
│   API Layer         │  API Gateway
├─────────────────────┤
│   Business Logic    │  Lambda
├─────────────────────┤
│   AI Layer          │  Bedrock
├─────────────────────┤
│   Data Layer        │  S3, DynamoDB
└─────────────────────┘
```

## Color Scheme

Use official AWS colors:

- **Compute** (Lambda): Orange (#D05C17)
- **Storage** (S3): Green (#277116)
- **Database** (DynamoDB): Blue (#3334B9)
- **AI/ML** (Bedrock): Teal (#116D5B)
- **Networking** (API Gateway): Purple (#5A30B5)
- **Management** (CloudWatch): Pink (#BC1356)

## Final Checklist

- [ ] All components labeled
- [ ] Arrows show direction
- [ ] Legend included
- [ ] Title added
- [ ] High resolution (300 DPI)
- [ ] Saved as PNG
- [ ] Added to repository
- [ ] Referenced in README

## Need Help?

- Draw.io tutorials: https://www.diagrams.net/doc/
- AWS Architecture Icons: https://aws.amazon.com/architecture/icons/
- Mermaid docs: https://mermaid.js.org/

---

**Once created, update README.md to show the diagram:**

```markdown
![Architecture](./docs/architecture.png)
```
