"""Main FastAPI application for Log Analyzer RAG"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import os
from utils.file_processor import FileProcessor
from utils.rag_engine import RAGEngine


app = FastAPI(title="Log Analyzer RAG", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory for uploads
UPLOAD_DIR = Path(__file__).parent.parent / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# Global RAG engine instance
rag_engine = None


@app.on_event("startup")
async def startup_event():
    """Initialize RAG engine on startup"""
    global rag_engine
    rag_engine = RAGEngine(model_name="mistral", embedding_model="nomic-embed-text")
    print("RAG Engine initialized successfully")


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "Server is running"}


@app.post("/upload-analyze")
async def upload_and_analyze(file: UploadFile = File(...)):
    """
    Upload a file and analyze it for issues
    
    Args:
        file: Uploaded file
        
    Returns:
        Analysis results including summary and issues
    """
    global rag_engine
    
    if not rag_engine:
        raise HTTPException(status_code=500, detail="RAG Engine not initialized")
    
    try:
        # Save uploaded file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Process file
        text_content = FileProcessor.process_file(str(file_path))
        
        if not text_content or text_content.startswith("Error"):
            return {
                "success": False,
                "error": text_content,
                "filename": file.filename
            }
        
        # Process document with RAG
        success = rag_engine.process_document(text_content)
        
        if not success:
            return {
                "success": False,
                "error": "Failed to process document",
                "filename": file.filename
            }
        
        # Get analysis
        summary = rag_engine.get_summary()
        issues = rag_engine.analyze_issues()
        
        # Clean up uploaded file
        os.remove(file_path)
        
        return {
            "success": True,
            "filename": file.filename,
            "summary": summary,
            "issues": issues,
            "message": "Analysis completed successfully"
        }
    
    except Exception as e:
        # Try to clean up
        try:
            if file_path.exists():
                os.remove(file_path)
        except:
            pass
        
        return {
            "success": False,
            "error": f"Server error: {str(e)}",
            "filename": file.filename
        }


@app.post("/query")
async def query_document(file: UploadFile = File(...), question: str = ""):
    """
    Upload a file and ask a custom question about it
    
    Args:
        file: Uploaded file
        question: Question to ask about the document
        
    Returns:
        Answer based on the document
    """
    global rag_engine
    
    if not rag_engine:
        raise HTTPException(status_code=500, detail="RAG Engine not initialized")
    
    if not question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    try:
        # Save uploaded file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Process file
        text_content = FileProcessor.process_file(str(file_path))
        
        if not text_content or text_content.startswith("Error"):
            return {
                "success": False,
                "error": text_content,
                "filename": file.filename
            }
        
        # Process document with RAG
        success = rag_engine.process_document(text_content)
        
        if not success:
            return {
                "success": False,
                "error": "Failed to process document",
                "filename": file.filename
            }
        
        # Query document
        answer = rag_engine.query(question)
        
        # Clean up uploaded file
        os.remove(file_path)
        
        return {
            "success": True,
            "filename": file.filename,
            "question": question,
            "answer": answer,
            "message": "Query completed successfully"
        }
    
    except Exception as e:
        # Try to clean up
        try:
            if file_path.exists():
                os.remove(file_path)
        except:
            pass
        
        return {
            "success": False,
            "error": f"Server error: {str(e)}",
            "filename": file.filename
        }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
