📊 LOG ANALYZER RAG - COMPLETE SETUP GUIDE
============================================

## 🎉 Great News!
Your complete AI RAG Log Analyzer application has been created!

Project Location: d:\Adi\First_Build\log-analyzer-rag\

---

## 🚀 QUICK START (3 Simple Steps)

### Step 1: Install Backend Dependencies
Open PowerShell/Terminal and run:

```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
pip install -r requirements.txt
```

### Step 2: Start Ollama
Open a NEW PowerShell/Terminal window and run:

```powershell
ollama serve
```

This keeps Ollama running. Leave this window open!

### Step 3: Start Backend Server
Open ANOTHER PowerShell/Terminal window and run:

```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
python app/main.py
```

You should see:
```
Uvicorn running on http://0.0.0.0:8000
```

### Step 4: Open Frontend
Open your browser and go to:
```
file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html
```

Or use Python's simple server:
```powershell
cd d:\Adi\First_Build\log-analyzer-rag\frontend
python -m http.server 8080
```
Then go to: http://localhost:8080

---

## 📋 FIRST RUN CHECKLIST

✅ Step 1: Pull Required Models (ONE TIME ONLY)

Before using the app, you need to download the AI models. Open PowerShell and run:

```powershell
ollama pull mistral
ollama pull nomic-embed-text
```

This may take a few minutes (models are 5-7 GB total).

✅ Step 2: Verify Everything Works

1. Open http://localhost:8000/health in browser
   - Should see: {"status":"ok","message":"Server is running"}

2. Open the frontend
   - Should load without errors

✅ Step 3: Test with a Sample File

Create a test log file:
```
[ERROR] Database connection failed at 14:32:15
[WARN] Retry attempt 1 of 3
[ERROR] Connection timeout after 30 seconds
[INFO] Service recovered at 14:33:42
```

Save as `test.log` and upload it to the app!

---

## 📁 PROJECT STRUCTURE

log-analyzer-rag/
├── backend/
│   ├── app/
│   │   ├── main.py              ← FastAPI server
│   │   └── utils/
│   │       ├── file_processor.py ← Reads files
│   │       └── rag_engine.py     ← AI analysis
│   ├── uploads/                  ← Temp files
│   └── requirements.txt
│
├── frontend/
│   ├── index.html                ← Web interface
│   ├── styles.css                ← Styling
│   └── script.js                 ← Interactions
│
├── README.md                      ← Full documentation
└── .env.example                   ← Configuration template

---

## 🎯 HOW TO USE

### Auto-Analyze Mode
1. Click upload area or drag a log/pdf/xml file
2. Click "🔍 Analyze File"
3. Get:
   - Summary of the document
   - All errors and issues detected

### Custom Query Mode
1. Upload a file
2. Go to "Custom Query" tab
3. Ask questions like:
   - "What are the critical errors?"
   - "Which services failed?"
   - "Show me database-related issues"
4. Get AI-powered answers

---

## ⚙️ FEATURES INCLUDED

✅ Multi-Format Support
   - .log, .txt, .pdf, .xml, .json, .docx files

✅ AI-Powered Analysis
   - Uses Ollama (runs locally on your machine)
   - No data sent to external servers

✅ RAG Technology
   - Retrieves relevant information
   - Generates accurate answers

✅ No Database Required
   - Instant results
   - No setup needed

✅ Beautiful UI
   - Drag-and-drop file upload
   - Real-time responses
   - Mobile-friendly design

---

## 🔧 TROUBLESHOOTING

### Problem: "Could not connect to server"
- Check Ollama is running (should have a terminal window open)
- Check backend is running on port 8000
- Verify no firewall blocking port 8000

### Problem: "Models not found"
Run these in PowerShell:
```powershell
ollama pull mistral
ollama pull nomic-embed-text
ollama list
```

### Problem: "File upload fails"
- Check file size (keep under 50MB)
- Verify file format is supported
- Check file is not corrupted

### Problem: "Slow analysis"
- Normal for first run (LLM warming up)
- Reduce file size for faster processing
- Large log files take more time

---

## 📚 SUPPORTED MODELS

Current Setup: mistral (recommended)

Other options (pull and change in app):
```powershell
ollama pull neural-chat    # Fast, good quality
ollama pull llama2         # Popular, stable
ollama pull dolphin-mixtral # Powerful but slow
```

Change in: backend/app/main.py (startup_event function)

---

## 🚀 NEXT STEPS

After confirming everything works:

1. **Test with Your Logs**
   - Upload real log files
   - Customize analysis questions

2. **Adjust Settings** (Optional)
   - Edit chunk_size in rag_engine.py for better accuracy
   - Change models for speed/quality tradeoff

3. **Add to Your Workflow**
   - Use for daily log analysis
   - Integrate with monitoring systems
   - Automate analysis scripts

4. **Enhance** (Future)
   - Add database for history
   - Multiple file upload
   - Export results to PDF
   - User accounts

---

## 📞 QUICK REFERENCE

Backend API: http://localhost:8000
Frontend UI: file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html

Endpoints:
- GET /health - Check server status
- POST /upload-analyze - Analyze file
- POST /query - Ask custom question

---

## ✨ YOU'RE ALL SET!

Your AI RAG Log Analyzer is ready to use!

Follow the Quick Start (3 Steps) above and you'll be analyzing logs with AI in minutes.

Questions or issues? Check the README.md for detailed documentation.

Happy analyzing! 🎉
