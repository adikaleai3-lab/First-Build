## 🎯 LOG ANALYZER RAG - SYSTEM ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER BROWSER                              │
│                  (Frontend - HTML/CSS/JS)                        │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  📊 Dashboard with File Upload Interface                │   │
│  │  - Drag & Drop File Upload                             │   │
│  │  - Auto-Analysis Tab                                    │   │
│  │  - Custom Query Tab                                     │   │
│  │  - Results Display                                      │   │
│  └──────────────────────────────────────────────────────────┘   │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTP Requests
                             ↓
┌────────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND (Port 8000)                  │
│                                                                  │
│  POST /upload-analyze        POST /query                        │
│       ↓                             ↓                           │
│  ┌─────────────┐             ┌─────────────┐                   │
│  │   FileProc  │ ────────→   │  RAG Engine │                   │
│  │ (Processor) │             │  (Analyzer) │                   │
│  └─────────────┘             └─────────────┘                   │
│       ↓                             ↓                           │
│  Extracts Text:             Uses LangChain:                     │
│  • PDF Reader              • Text Splitting                     │
│  • XML Parser              • Embeddings                         │
│  • JSON Parser             • Vector Store (FAISS)              │
│  • Text/Log Reader         • Retrieval QA                      │
│  • Docx Extractor          • LLM Querying                      │
│                                    ↓                            │
│                            Returns Analysis Results             │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ↓
┌────────────────────────────────────────────────────────────────┐
│                   LOCAL AI SERVICES (Ollama)                    │
│                                                                  │
│  ┌──────────────────────┐  ┌──────────────────────┐             │
│  │   LLM Model          │  │  Embedding Model     │             │
│  │   (mistral)          │  │  (nomic-embed-text)  │             │
│  │                      │  │                      │             │
│  │ • Analysis           │  │ • Text to Vectors    │             │
│  │ • Issue Detection    │  │ • Semantic Search    │             │
│  │ • Summarization      │  │ • Similarity Match   │             │
│  │ • QA Responses       │  │                      │             │
│  └──────────────────────┘  └──────────────────────┘             │
│                                                                  │
│  All processing happens LOCALLY - No data leaves your machine!  │
└────────────────────────────────────────────────────────────────┘
```

---

## 🔄 REQUEST FLOW DIAGRAM

### Auto-Analysis Flow:
```
User Upload File
       ↓
   [Frontend]
       ↓
POST /upload-analyze (file)
       ↓
   [Backend]
       ├─→ Save file temporarily
       ├─→ Detect file type
       ├─→ Extract text content
       ├─→ Create embeddings (Ollama)
       ├─→ Build vector store (FAISS)
       ├─→ Query for issues (LLM)
       ├─→ Query for summary (LLM)
       ├─→ Delete temp file
       └─→ Return results JSON
       ↓
  [Frontend]
   Display Results
       ├─→ Show Summary
       └─→ Show Issues
```

### Custom Query Flow:
```
User Upload + Ask Question
       ↓
   [Frontend]
       ↓
POST /query (file, question)
       ↓
   [Backend]
       ├─→ Save file temporarily
       ├─→ Extract text content
       ├─→ Create embeddings (Ollama)
       ├─→ Build vector store (FAISS)
       ├─→ Retrieve relevant chunks
       ├─→ Send to LLM with context
       ├─→ Delete temp file
       └─→ Return answer JSON
       ↓
  [Frontend]
   Display Results
       ├─→ Show Question
       └─→ Show Answer
```

---

## 📦 COMPONENT BREAKDOWN

### Frontend (JavaScript)
```
index.html
├── Upload Zone
├── Tab Navigation
├── Analysis Section
│   ├── Auto Analyze Button
│   ├── Summary Display
│   └── Issues Display
└── Query Section
    ├── Question Input
    ├── Query Button
    └── Results Display

styles.css
├── Layout & Grid
├── Color Theme
├── Responsive Design
└── Animations

script.js
├── File Upload Handling
├── Drag & Drop Logic
├── API Communication
├── Results Rendering
└── Error Handling
```

### Backend (Python)

#### main.py (FastAPI App)
```
- Health Check Endpoint
- Upload & Analyze Endpoint
- Query Endpoint
- CORS Middleware
- Startup Event (Initialize RAG Engine)
```

#### file_processor.py (File Handling)
```
FileProcessor Class
├── detect file type
├── _read_pdf() - PyPDF2
├── _read_xml() - ElementTree
├── _read_docx() - python-docx
├── _read_json() - json
└── _read_text() - plain text
```

#### rag_engine.py (AI Analysis)
```
RAGEngine Class
├── __init__() - Initialize LLM & Embeddings (Ollama)
├── process_document() - Create vector store (FAISS)
├── analyze_issues() - Find problems in document
├── get_summary() - Create document summary
└── query() - Answer custom questions
```

### Configuration
```
config.py - All Settings
.env.example - Environment Variables
requirements.txt - Python Dependencies
```

---

## 🔌 API SCHEMA

### 1. Health Check
```
GET /health

Response:
{
  "status": "ok",
  "message": "Server is running"
}
```

### 2. Upload and Analyze
```
POST /upload-analyze

Request:
- Content-Type: multipart/form-data
- Body: { file: <file_object> }

Response (Success):
{
  "success": true,
  "filename": "logfile.log",
  "summary": "This is a system log from...",
  "issues": "Found the following issues:\n1. ERROR: Database...",
  "message": "Analysis completed successfully"
}

Response (Error):
{
  "success": false,
  "error": "File processing error...",
  "filename": "logfile.log"
}
```

### 3. Custom Query
```
POST /query

Request:
- Content-Type: multipart/form-data
- Body: { 
    file: <file_object>,
    question: "What are the database errors?"
  }

Response (Success):
{
  "success": true,
  "filename": "logfile.log",
  "question": "What are the database errors?",
  "answer": "The database errors found are...",
  "message": "Query completed successfully"
}

Response (Error):
{
  "success": false,
  "error": "Error analyzing document...",
  "filename": "logfile.log"
}
```

---

## 🛠️ TECHNOLOGY STACK

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with gradients & animations
- **Vanilla JavaScript** - No frameworks (lightweight)
- **Fetch API** - HTTP communication

### Backend
- **Python 3.8+** - Language
- **FastAPI** - Web framework
- **Uvicorn** - ASGI server
- **LangChain** - RAG framework
- **FAISS** - Vector database (in-memory)
- **PyPDF2** - PDF parsing
- **python-docx** - DOCX parsing
- **beautifulsoup4** - HTML/XML parsing

### AI/ML
- **Ollama** - Local LLM runtime
- **Mistral** - LLM model (7B parameters)
- **nomic-embed-text** - Embedding model
- **FAISS** - Vector similarity search

---

## 📊 DATA FLOW EXAMPLE

### Example: Analyzing an Error Log

```
Step 1: File Upload
────────────────────
User File: error.log (10 KB)
Content: [ERROR] Database connection failed...

Step 2: File Processing
────────────────────
- Detect: .log file
- Read: Extract all text content
- Result: ~5000 characters of text

Step 3: Text Chunking
────────────────────
- Split into 500-char chunks
- 10 chunks created with 50-char overlap
- Each chunk ~ 500 characters

Step 4: Embedding & Vector Store
────────────────────
- Send each chunk to embedding model
- Generate 768-dimensional vectors
- Store in FAISS vector database
- Build similarity index

Step 5: Analysis Queries
────────────────────
Query 1: "Identify and summarize all errors..."
  ├─ Retrieve 5 most relevant chunks
  ├─ Send to LLM with context
  └─ Response: "Found 3 critical errors..."

Query 2: "Provide a summary..."
  ├─ Retrieve 5 most relevant chunks
  ├─ Send to LLM with context
  └─ Response: "This log shows a service failure..."

Step 6: Return Results
────────────────────
{
  summary: "This log shows...",
  issues: "Found the following errors..."
}

Step 7: Cleanup
────────────────────
- Delete temporary file
- Clear vector store
- Release memory
```

---

## ⚡ PERFORMANCE CHARACTERISTICS

```
File Size    | Processing Time | Memory Usage
─────────────┼─────────────────┼─────────────
< 1 MB       | 5-10 seconds    | ~ 500 MB
1-5 MB       | 10-30 seconds   | ~ 1 GB
5-10 MB      | 30-60 seconds   | ~ 1.5 GB
> 10 MB      | 60+ seconds     | > 2 GB
```

Factors Affecting Speed:
- File format (plain text faster than PDF)
- Model size (Mistral 7B: medium speed)
- System hardware (CPU/RAM/GPU)
- Chunk size (smaller = faster but less context)

---

## 🚀 OPTIMIZATION TIPS

1. **Faster Processing**
   - Reduce CHUNK_SIZE from 500 to 300
   - Use smaller models (mistral is already small)
   - Process smaller files

2. **Better Accuracy**
   - Increase CHUNK_SIZE to 800
   - Use CHUNK_OVERLAP of 100+
   - Ask specific questions

3. **Memory Optimization**
   - Process files one at a time
   - Clean up after each analysis
   - Monitor system RAM

---

**System is optimized for instant results with good accuracy!** 🎉
