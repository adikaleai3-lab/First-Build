# 🎯 GETTING STARTED - COMPLETE GUIDE

Welcome to your **AI-Powered RAG Log Analyzer**! This guide will get you up and running in minutes.

## ⚡ 5-MINUTE QUICK START

### 1️⃣ Verify Setup (30 seconds)
Open PowerShell and run:
```powershell
cd d:\Adi\First_Build\log-analyzer-rag
python verify_setup.py
```
Should see: "✓ All files and directories present!"

### 2️⃣ Install Python Packages (2 minutes)
```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
pip install -r requirements.txt
```

### 3️⃣ Start Ollama (1 minute)
Open a **NEW PowerShell window** and run:
```powershell
ollama serve
```
**Keep this window open!** This is your AI engine.

### 4️⃣ Start Backend Server (1 minute)
Open a **SECOND NEW PowerShell window** and run:
```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
python app/main.py
```
Should see: `Uvicorn running on http://0.0.0.0:8000`
**Keep this window open!** This is your API server.

### 5️⃣ Open Frontend (1 minute)
Open your browser and go to:
```
file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html
```

**That's it!** 🎉 You're ready to analyze logs!

---

## 🔧 DETAILED SETUP INSTRUCTIONS

### Step 1: Download & Install Models

This is a one-time setup. Open PowerShell and run:

```powershell
# Download the main AI model (5-6 GB)
ollama pull mistral

# Download the embedding model (1 GB)
ollama pull nomic-embed-text
```

This may take 5-10 minutes depending on your internet. You'll see download progress.

**What are these?**
- **mistral**: The language model that analyzes your logs
- **nomic-embed-text**: The model that converts text to vectors for searching

### Step 2: Install Python Dependencies

The backend needs Python libraries. Run:

```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
pip install -r requirements.txt
```

This will install:
- fastapi (web framework)
- langchain (RAG framework)
- ollama (AI integration)
- PyPDF2 (PDF reading)
- And more...

This takes 2-3 minutes.

### Step 3: Start All Services

You need **3 terminal windows open** (yes, three!):

#### Terminal 1: Start Ollama
```powershell
ollama serve
```
Output:
```
2024-12-28 14:30:00 INFO starting ollama server
```

#### Terminal 2: Start Backend
```powershell
cd d:\Adi\First_Build\log-analyzer-rag\backend
python app/main.py
```
Output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
```

#### Terminal 3: Optional - Frontend Server
You can open the file directly, but for better experience use:
```powershell
cd d:\Adi\First_Build\log-analyzer-rag\frontend
python -m http.server 8080
```
Then go to: http://localhost:8080

Or simply open: `file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html`

---

## ✅ VERIFY EVERYTHING WORKS

### Test 1: Server Health Check
Open browser and go to:
```
http://localhost:8000/health
```

Should see:
```json
{"status":"ok","message":"Server is running"}
```

### Test 2: Load Frontend
Go to:
```
file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html
```

Should see:
- Purple header with "📊 Log Analyzer AI"
- Upload area with drag-and-drop
- Two tabs: "Auto Analyze" and "Custom Query"

### Test 3: Test Upload
1. Create a sample file: `test.log`
   ```
   [ERROR] Database connection failed at 14:32:15
   [WARN] Retry attempt 1 of 3
   [ERROR] Connection timeout after 30 seconds
   [INFO] Service recovered at 14:33:42
   ```

2. Upload it to the app
3. Click "🔍 Analyze File"
4. Should see summary and issues detected!

If all tests pass, **you're ready!** 🎊

---

## 🚀 HOW TO USE

### Basic Workflow

#### 1. Upload a File
- Click the upload area or drag-drop
- Supports: .log, .txt, .pdf, .xml, .json, .docx

#### 2. Auto Analyze (Easiest)
- Click "🔍 Analyze File"
- Wait for results (5-30 seconds)
- View:
  - 📝 Summary
  - ⚠️ Issues found

#### 3. Custom Query (For Specific Questions)
- Switch to "Custom Query" tab
- Type your question, e.g.:
  - "What are the database errors?"
  - "Which services failed?"
  - "Show all connection timeouts"
- Click "💬 Get Answer"
- Get AI-powered response based on your file

---

## 🎨 FIRST-TIME EXPERIENCE

### What You'll See

#### Auto Analyze Results:
```
📝 Summary:
This system log shows a database service failure at 14:32 UTC with recovery 
at 14:33 UTC. The failure was due to connection timeout and the system 
automatically retried and recovered successfully.

⚠️ Issues & Errors:
1. CRITICAL: Database connection failed at 14:32:15
   Impact: Service unavailability
   
2. HIGH: Connection timeout after 30 seconds
   Impact: Service degradation

3. MEDIUM: Retry attempt needed (1 of 3)
   Impact: Delayed recovery
```

#### Custom Query Response:
```
Question: "What are the main issues?"

Answer: The main issues identified in this log are:
1. A critical database connection failure that occurred at 14:32:15
2. A connection timeout that prevented immediate recovery
3. Automatic retry mechanism that successfully recovered the service

The system appears to be designed with proper failover capabilities, 
as evidenced by successful recovery at 14:33:42.
```

---

## 🔧 CUSTOMIZATION

### Change AI Model

Edit `backend/config.py`:
```python
LLM_MODEL = "mistral"  # Change to:
                       # "neural-chat" (faster)
                       # "llama2" (popular)
                       # "dolphin-mixtral" (most powerful but slow)
```

Then restart backend with `python app/main.py`

### Customize Analysis

Edit `backend/config.py` - Change PROMPTS section:

```python
ISSUE_ANALYSIS_PROMPT = """
Your custom prompt here. This tells the AI what to look for.
"""
```

### Change UI Colors

Edit `frontend/styles.css`:

Find:
```css
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
```

Replace with any color gradient you like!

### Adjust Processing Speed

Edit `backend/config.py`:

```python
CHUNK_SIZE = 500  # Lower = faster but less context
CHUNK_OVERLAP = 50  # Lower = faster but less continuity
```

---

## 🐛 TROUBLESHOOTING

### Problem: "Could not connect to server"

**Solution:**
1. Check Ollama is running (Terminal 1)
2. Check backend is running (Terminal 2)
3. Check port 8000 is not blocked

**Try:**
```powershell
# Check if port 8000 is in use
netstat -ano | findstr :8000

# If something is using it, kill the process
taskkill /PID <PID> /F
```

### Problem: "Models not found" or "Connection refused"

**Solution:**
Make sure you ran:
```powershell
ollama pull mistral
ollama pull nomic-embed-text
ollama list
```

**Try:**
```powershell
# Restart Ollama
ollama serve

# In another terminal, check models
ollama list
```

### Problem: File upload fails

**Solution:**
1. Check file size (max 50 MB)
2. Verify file format is supported
3. Check file is not corrupted
4. Try with a plain text file first

### Problem: Analysis is very slow

**Solution:**
- First run is slower (models warming up)
- Large files take time (normal!)
- Try smaller file first
- Reduce CHUNK_SIZE in config.py

---

## 📚 DOCUMENTATION FILES

**Read these in order:**

1. **QUICKSTART.md** ← You are here!
   Quick reference, 5-10 minutes

2. **README.md**
   Complete documentation, 20-30 minutes

3. **PROJECT_SUMMARY.md**
   Feature overview, 10-15 minutes

4. **ARCHITECTURE.md**
   How it all works together, 15-20 minutes

5. **FILE_LISTING.md**
   What's in each file, reference

---

## 💡 TIPS & TRICKS

### Tip 1: Test with Sample Log
```
[2024-12-28 10:00:00] INFO: Service started
[2024-12-28 10:00:15] ERROR: Connection to database failed
[2024-12-28 10:00:16] INFO: Retrying connection attempt 1/3
[2024-12-28 10:00:31] ERROR: Retry failed - timeout
[2024-12-28 10:00:32] INFO: Retrying connection attempt 2/3
[2024-12-28 10:00:47] ERROR: Retry failed - timeout
[2024-12-28 10:00:48] INFO: Retrying connection attempt 3/3
[2024-12-28 10:01:03] INFO: Connection restored
```

### Tip 2: Ask Good Questions
Instead of:
- "Tell me about the file"

Ask:
- "What specific errors occurred?"
- "Which components failed and why?"
- "What was the timeline of events?"

### Tip 3: Combine with Other Tools
- Use `grep` to extract relevant logs first
- Combine multiple logs into one file
- Use as part of your monitoring workflow

### Tip 4: Keep Terminal Windows Open
Don't close the Ollama and backend terminals!
They need to keep running.

---

## 🎓 LEARNING MORE

### Understand RAG
RAG = Retrieval-Augmented Generation
- Retrieves relevant parts of your document
- Generates answers based on retrieved content
- Better than asking LLM alone
- More accurate for specific documents

### Key Technologies
- **FastAPI**: Modern Python web framework
- **LangChain**: Orchestrates RAG workflow
- **Ollama**: Runs AI models locally
- **FAISS**: Vector similarity search
- **Embeddings**: Convert text to vectors

---

## 🚀 NEXT STEPS

1. **Verify Setup**
   ```powershell
   python verify_setup.py
   ```

2. **Download Models** (one-time)
   ```powershell
   ollama pull mistral
   ollama pull nomic-embed-text
   ```

3. **Install Dependencies**
   ```powershell
   pip install -r backend/requirements.txt
   ```

4. **Start Services** (3 terminal windows)
   - Terminal 1: `ollama serve`
   - Terminal 2: `python backend/app/main.py`
   - Terminal 3: Open browser with frontend URL

5. **Test Upload**
   - Create sample log file
   - Upload and analyze

6. **Try Custom Query**
   - Ask specific questions
   - See AI analyze your data

---

## 📞 QUICK REFERENCE

### Essential Commands
```powershell
# Install packages
pip install -r backend/requirements.txt

# Pull AI models
ollama pull mistral
ollama pull nomic-embed-text

# List downloaded models
ollama list

# Start Ollama (Terminal 1)
ollama serve

# Start backend (Terminal 2)
python backend/app/main.py

# Verify setup
python verify_setup.py

# Start frontend server (Terminal 3, optional)
python -m http.server 8080
```

### URLs
```
Health Check: http://localhost:8000/health
Frontend:     file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html
Frontend Alt: http://localhost:8080
API:          http://localhost:8000
```

### Files to Edit
- Settings: `backend/config.py`
- API endpoints: `backend/app/main.py`
- File processing: `backend/app/utils/file_processor.py`
- AI logic: `backend/app/utils/rag_engine.py`
- UI styling: `frontend/styles.css`
- UI layout: `frontend/index.html`

---

## ✨ YOU'RE ALL SET!

Your AI RAG Log Analyzer is ready to go!

### Current Status:
✅ Project complete
✅ All files created
✅ Ready to configure
✅ Ready to run

### Time to First Analysis:
⏱️ 10-15 minutes (including model download)

### Difficulty Level:
📊 Beginner-friendly (just copy-paste commands)

---

## 🎉 FINAL NOTES

- **First run will be slower** (models loading)
- **Large files take time** (normal process)
- **No data sent anywhere** (everything local)
- **Files auto-deleted** (after processing)
- **All settings customizable** (in config.py)

**Questions?** Check README.md or ARCHITECTURE.md

---

**Happy analyzing! 🚀✨**

Built with ❤️ using Ollama, LangChain, FastAPI & FAISS
