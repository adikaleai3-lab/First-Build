@echo off
REM Log Analyzer RAG - Windows Setup Script
REM This script sets up the project and starts all services

setlocal enabledelayedexpansion

echo.
echo ========================================
echo  Log Analyzer RAG - Setup & Launch
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if Ollama is installed
ollama --version >nul 2>&1
if errorlevel 1 (
    echo [WARNING] Ollama is not installed or not in PATH
    echo Please install Ollama from https://ollama.ai
    echo.
    pause
)

echo [1/4] Checking backend dependencies...
cd /d "%~dp0backend"
if not exist "venv" (
    echo [2/4] Creating Python virtual environment...
    python -m venv venv
)

echo [3/4] Installing Python packages...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt

if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

echo [4/4] Setup complete!
echo.
echo ========================================
echo  Starting Services
echo ========================================
echo.
echo Starting Ollama (if not running)...
echo Note: Ollama should be running in a separate terminal
echo        Run: ollama serve
echo.
echo Starting FastAPI Backend...
echo Server will be available at: http://localhost:8000
echo.
python app/main.py

pause
