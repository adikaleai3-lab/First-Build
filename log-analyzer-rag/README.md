# Log Analyzer RAG - AI-Powered Log Analysis

A sophisticated web application that uses RAG (Retrieval-Augmented Generation) with Ollama to analyze log files, PDFs, and other documents intelligently.

## 🚀 Features

- **Multi-format Support**: Analyze .log, .txt, .pdf, .xml, .json, .docx files
- **AI-Powered Analysis**: Uses Ollama with local LLMs for intelligent analysis
- **RAG Technology**: Retrieval-Augmented Generation for accurate document understanding
- **Issue Detection**: Automatically identifies and summarizes errors, warnings, and critical issues
- **Custom Queries**: Ask custom questions about your documents
- **No Database**: Instant results with in-memory processing
- **Beautiful UI**: Modern, responsive web interface

## 📋 Prerequisites

- Python 3.8+
- Ollama installed and running
- Modern web browser

## 🔧 Installation

### 1. Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Verify Ollama Installation

Make sure Ollama is running. You can check by opening a terminal and running:

```bash
ollama --version
```

If not installed, download from [ollama.ai](https://ollama.ai)

### 3. Pull Required Models

In a new terminal, pull the required models:

```bash
# LLM for analysis and reasoning
ollama pull mistral

# Embedding model for RAG
ollama pull nomic-embed-text
```

Models will be downloaded automatically on first use.

## 🎯 Quick Start

### Terminal 1: Start Ollama (if not running)

```bash
ollama serve
```

### Terminal 2: Start Backend Server

```bash
cd backend
python app/main.py
```

The API will be available at: `http://localhost:8000`

### Terminal 3: Open Frontend

Option A - Using Python's built-in server:
```bash
cd frontend
python -m http.server 8080
```

Then open browser and go to: `http://localhost:8080`

Option B - Direct file open:
Simply open `frontend/index.html` in your browser.

## 📁 Project Structure

```
log-analyzer-rag/
├── backend/
│   ├── app/
│   │   ├── main.py                 # FastAPI application
│   │   └── utils/
│   │       ├── file_processor.py    # File format handling
│   │       └── rag_engine.py        # RAG engine with Ollama
│   ├── uploads/                     # Temporary upload directory
│   └── requirements.txt             # Python dependencies
│
├── frontend/
│   ├── index.html                   # Main UI
│   ├── styles.css                   # Styling
│   └── script.js                    # Frontend logic
│
└── README.md                        # This file
```

## 🔌 API Endpoints

### Health Check
```
GET /health
```

### Upload and Auto-Analyze
```
POST /upload-analyze
Body: file (multipart/form-data)
Returns: {
  success: boolean,
  summary: string,
  issues: string,
  filename: string
}
```

### Custom Query
```
POST /query
Body: 
  - file (multipart/form-data)
  - question (string)
Returns: {
  success: boolean,
  question: string,
  answer: string,
  filename: string
}
```

## 💡 Usage Examples

### Example 1: Analyze a Log File

1. Click on the upload area or drag-drop a `.log` file
2. Click "Analyze File"
3. View the automatic summary and detected issues

### Example 2: Custom Query

1. Upload your document
2. Switch to "Custom Query" tab
3. Ask a question like "What are the database connection errors?"
4. Get AI-powered answers

## ⚙️ Configuration

### Model Selection

To use different models, edit [backend/app/main.py](backend/app/main.py):

```python
# Change line in startup_event():
rag_engine = RAGEngine(
    model_name="neural-chat",  # Change model
    embedding_model="nomic-embed-text"
)
```

Available models (pull with `ollama pull <model>`):
- `mistral` (recommended, 7B)
- `neural-chat` (7B)
- `llama2` (7B/13B)
- `dolphin-mixtral` (8x7B)

### Document Processing

Adjust chunk sizes in [backend/app/utils/rag_engine.py](backend/app/utils/rag_engine.py):

```python
def process_document(self, text: str, chunk_size: int = 500, chunk_overlap: int = 50):
```

- `chunk_size`: Size of text chunks (higher = more context)
- `chunk_overlap`: Overlap between chunks (higher = more continuity)

## 🐛 Troubleshooting

### "RAG Engine not initialized"
- Check Ollama is running: `ollama serve` in separate terminal
- Verify models are pulled: `ollama list`

### "Could not connect to server"
- Backend must run on `http://localhost:8000`
- Check no other service is using port 8000

### File Upload Fails
- Check file size (large files may timeout)
- Verify file format is supported
- Check `backend/uploads/` directory exists

### Slow Responses
- RAG processing takes time depending on file size
- Reduce `chunk_size` for faster processing
- Use smaller models like `mistral` instead of larger ones

## 📊 Supported File Formats

| Format | Extension | Support |
|--------|-----------|---------|
| Log Files | .log | ✅ Full |
| Text Files | .txt | ✅ Full |
| PDF | .pdf | ✅ Full |
| XML | .xml | ✅ Full |
| JSON | .json | ✅ Full |
| Word Docs | .docx | ✅ Full |

## 🔒 Security Notes

- Uploaded files are processed and deleted immediately
- No data is stored in database
- All processing is local via Ollama
- CORS enabled for localhost development

## 🚀 Performance Tips

1. **Use appropriate chunk sizes**: Larger chunks = slower but more context
2. **Model selection**: Mistral is good balance of speed/quality
3. **Hardware**: More RAM and GPU = faster processing
4. **Embeddings**: `nomic-embed-text` is fast and accurate

## 📝 Development

To extend the application:

1. **Add new file formats**: Edit [backend/app/utils/file_processor.py](backend/app/utils/file_processor.py)
2. **Change RAG behavior**: Edit [backend/app/utils/rag_engine.py](backend/app/utils/rag_engine.py)
3. **Add new endpoints**: Edit [backend/app/main.py](backend/app/main.py)
4. **Customize UI**: Edit [frontend/index.html](frontend/index.html) and [frontend/styles.css](frontend/styles.css)

## 🔄 Future Enhancements

- [ ] Database support for conversation history
- [ ] Multiple document analysis
- [ ] Export results to PDF/JSON
- [ ] Advanced filtering and search
- [ ] User accounts and history
- [ ] Real-time streaming responses
- [ ] Support for more file formats
- [ ] Multi-language support

## 📄 License

MIT License - Feel free to use and modify

## 🤝 Support

For issues, questions, or suggestions, please check:
1. Ollama is running and models are pulled
2. Backend port 8000 is available
3. File format is supported
4. File is not corrupted

## 📚 Resources

- [Ollama Documentation](https://github.com/ollama/ollama)
- [LangChain Documentation](https://python.langchain.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [FAISS Vector Store](https://facebook.research.ai/tools/faiss/)

---

Made with ❤️ for better log analysis
