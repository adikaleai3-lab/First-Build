"""Configuration file for Log Analyzer RAG"""

# ==========================================
# OLLAMA CONFIGURATION
# ==========================================

# Main LLM Model for analysis
# Options: mistral, neural-chat, llama2, dolphin-mixtral
LLM_MODEL = "mistral"

# Embedding model for RAG
# Options: nomic-embed-text (recommended), mxbai-embed-large
EMBEDDING_MODEL = "nomic-embed-text"

# Ollama server endpoint
OLLAMA_HOST = "http://localhost:11434"

# ==========================================
# RAG CONFIGURATION
# ==========================================

# Size of text chunks for RAG processing
# Larger = more context, slower processing
CHUNK_SIZE = 500

# Overlap between consecutive chunks
# Higher = more continuity, slower processing
CHUNK_OVERLAP = 50

# Number of chunks to retrieve for each query
# Higher = more context, slower processing
RETRIEVER_K = 5

# ==========================================
# API CONFIGURATION
# ==========================================

# API host and port
API_HOST = "0.0.0.0"
API_PORT = 8000

# Enable auto-reload (False for production)
API_RELOAD = True

# ==========================================
# FILE UPLOAD CONFIGURATION
# ==========================================

# Maximum file size in bytes (50 MB)
MAX_FILE_SIZE = 52428800

# Supported file extensions
SUPPORTED_FORMATS = ['.log', '.txt', '.pdf', '.xml', '.json', '.docx']

# ==========================================
# LLM PROMPTS (Customize Analysis Behavior)
# ==========================================

ISSUE_ANALYSIS_PROMPT = """Identify and summarize all errors, warnings, exceptions, failures, 
and critical issues in this document. List each issue with its severity level (CRITICAL, HIGH, MEDIUM, LOW).
Be specific about line numbers or timestamps if available."""

SUMMARY_PROMPT = """Provide a comprehensive but concise summary of this document in 3-5 sentences. 
Focus on the main topics, key events, and important findings."""

# ==========================================
# PROCESSING CONFIGURATION
# ==========================================

# Temperature for LLM (0.0-1.0)
# Lower = more deterministic/focused
# Higher = more creative/varied
LLM_TEMPERATURE = 0.1

# Whether to show verbose logging
VERBOSE = True

# Number of retries for failed API calls
MAX_RETRIES = 3
