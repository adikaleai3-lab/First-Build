#!/usr/bin/env python3
"""
Log Analyzer RAG - Quick Verification Script
Checks if all components are properly set up
"""

import os
import sys
from pathlib import Path

# Colors for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

def print_header(text):
    print(f"\n{BLUE}{'='*50}{RESET}")
    print(f"{BLUE}{text}{RESET}")
    print(f"{BLUE}{'='*50}{RESET}\n")

def check_file(path, name):
    if os.path.exists(path):
        print(f"{GREEN}✓{RESET} {name}")
        return True
    else:
        print(f"{RED}✗{RESET} {name} - NOT FOUND")
        return False

def check_directory(path, name):
    if os.path.isdir(path):
        print(f"{GREEN}✓{RESET} {name} directory")
        return True
    else:
        print(f"{RED}✗{RESET} {name} directory - NOT FOUND")
        return False

def main():
    print_header("Log Analyzer RAG - Setup Verification")
    
    project_root = Path(__file__).parent
    backend_dir = project_root / "backend"
    frontend_dir = project_root / "frontend"
    app_dir = backend_dir / "app"
    utils_dir = app_dir / "utils"
    
    all_good = True
    
    # Check root files
    print(f"{YELLOW}Checking Root Files...{RESET}")
    root_files = [
        ("README.md", project_root / "README.md"),
        ("QUICKSTART.md", project_root / "QUICKSTART.md"),
        ("PROJECT_SUMMARY.md", project_root / "PROJECT_SUMMARY.md"),
        ("ARCHITECTURE.md", project_root / "ARCHITECTURE.md"),
        ("FILE_LISTING.md", project_root / "FILE_LISTING.md"),
        (".env.example", project_root / ".env.example"),
        ("run-backend.bat", project_root / "run-backend.bat"),
        ("run-backend.sh", project_root / "run-backend.sh"),
    ]
    
    for name, path in root_files:
        if not check_file(path, name):
            all_good = False
    
    # Check backend structure
    print(f"\n{YELLOW}Checking Backend Structure...{RESET}")
    backend_files = [
        ("config.py", backend_dir / "config.py"),
        ("requirements.txt", backend_dir / "requirements.txt"),
    ]
    
    for name, path in backend_files:
        if not check_file(path, f"backend/{name}"):
            all_good = False
    
    if not check_directory(backend_dir / "app", "backend/app"):
        all_good = False
    
    if not check_directory(backend_dir / "uploads", "backend/uploads"):
        all_good = False
    
    # Check app files
    print(f"\n{YELLOW}Checking App Files...{RESET}")
    app_files = [
        ("__init__.py", app_dir / "__init__.py"),
        ("main.py", app_dir / "main.py"),
    ]
    
    for name, path in app_files:
        if not check_file(path, f"app/{name}"):
            all_good = False
    
    if not check_directory(utils_dir, "app/utils"):
        all_good = False
    
    # Check utils files
    print(f"\n{YELLOW}Checking Utils Files...{RESET}")
    utils_files = [
        ("__init__.py", utils_dir / "__init__.py"),
        ("file_processor.py", utils_dir / "file_processor.py"),
        ("rag_engine.py", utils_dir / "rag_engine.py"),
    ]
    
    for name, path in utils_files:
        if not check_file(path, f"utils/{name}"):
            all_good = False
    
    # Check frontend files
    print(f"\n{YELLOW}Checking Frontend Files...{RESET}")
    frontend_files = [
        ("index.html", frontend_dir / "index.html"),
        ("styles.css", frontend_dir / "styles.css"),
        ("script.js", frontend_dir / "script.js"),
    ]
    
    for name, path in frontend_files:
        if not check_file(path, f"frontend/{name}"):
            all_good = False
    
    # Summary
    print_header("Verification Summary")
    
    if all_good:
        print(f"{GREEN}✓ All files and directories present!{RESET}\n")
        print(f"{BLUE}Next Steps:{RESET}")
        print(f"1. Install Python dependencies:")
        print(f"   {YELLOW}pip install -r backend/requirements.txt{RESET}\n")
        print(f"2. Start Ollama (in separate terminal):")
        print(f"   {YELLOW}ollama serve{RESET}\n")
        print(f"3. Pull required models (if not done already):")
        print(f"   {YELLOW}ollama pull mistral{RESET}")
        print(f"   {YELLOW}ollama pull nomic-embed-text{RESET}\n")
        print(f"4. Start backend server:")
        print(f"   {YELLOW}python backend/app/main.py{RESET}\n")
        print(f"5. Open frontend in browser:")
        print(f"   {YELLOW}file:///d:/Adi/First_Build/log-analyzer-rag/frontend/index.html{RESET}\n")
        print(f"{GREEN}Happy analyzing! 🎉{RESET}\n")
        return 0
    else:
        print(f"{RED}✗ Some files are missing!{RESET}\n")
        print(f"{YELLOW}Please ensure all files were created properly.{RESET}\n")
        return 1

if __name__ == "__main__":
    sys.exit(main())
