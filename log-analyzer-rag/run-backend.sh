#!/bin/bash

# Log Analyzer RAG - Linux/Mac Setup Script

echo ""
echo "========================================"
echo "  Log Analyzer RAG - Setup & Launch"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed"
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "[WARNING] Ollama is not installed"
    echo "Please install Ollama from https://ollama.ai"
    echo ""
fi

cd "$(dirname "$0")/backend"

echo "[1/4] Checking backend dependencies..."

if [ ! -d "venv" ]; then
    echo "[2/4] Creating Python virtual environment..."
    python3 -m venv venv
fi

echo "[3/4] Installing Python packages..."
source venv/bin/activate
pip install -q -r requirements.txt

if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi

echo "[4/4] Setup complete!"
echo ""
echo "========================================"
echo "  Starting Services"
echo "========================================"
echo ""
echo "Starting FastAPI Backend..."
echo "Server will be available at: http://localhost:8000"
echo ""
python3 app/main.py
