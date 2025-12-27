// API Configuration
const API_BASE_URL = 'http://localhost:8000';

// DOM Elements
const uploadArea = document.getElementById('uploadArea');
const fileInput = document.getElementById('fileInput');
const fileName = document.getElementById('fileName');
const analyzeBtn = document.getElementById('analyzeBtn');
const queryBtn = document.getElementById('queryBtn');
const questionInput = document.getElementById('questionInput');
const loadingSpinner = document.getElementById('loadingSpinner');
const errorMessage = document.getElementById('errorMessage');
const successMessage = document.getElementById('successMessage');

let selectedFile = null;

// File Upload Handling
uploadArea.addEventListener('click', () => fileInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        fileInput.files = files;
        handleFileSelect();
    }
});

fileInput.addEventListener('change', handleFileSelect);

function handleFileSelect() {
    const files = fileInput.files;
    if (files.length > 0) {
        selectedFile = files[0];
        fileName.textContent = `✓ Selected: ${selectedFile.name}`;
        fileName.classList.add('show');
        
        // Enable buttons
        analyzeBtn.disabled = false;
        queryBtn.disabled = false;
        questionInput.disabled = false;
        
        hideMessages();
    }
}

// Tab Switching
document.querySelectorAll('.tab-button').forEach(button => {
    button.addEventListener('click', () => {
        const tabName = button.dataset.tab;
        
        // Hide all tabs
        document.querySelectorAll('.tab-content').forEach(tab => {
            tab.classList.remove('active');
        });
        
        // Remove active from all buttons
        document.querySelectorAll('.tab-button').forEach(btn => {
            btn.classList.remove('active');
        });
        
        // Show selected tab
        document.getElementById(tabName).classList.add('active');
        button.classList.add('active');
        
        hideMessages();
    });
});

// Analyze Button
analyzeBtn.addEventListener('click', async () => {
    if (!selectedFile) {
        showError('Please select a file first');
        return;
    }
    
    await analyzeFile();
});

// Query Button
queryBtn.addEventListener('click', async () => {
    if (!selectedFile) {
        showError('Please select a file first');
        return;
    }
    
    const question = questionInput.value.trim();
    if (!question) {
        showError('Please enter a question');
        return;
    }
    
    await queryFile(question);
});

// Analyze File Function
async function analyzeFile() {
    showLoading(true);
    hideMessages();
    
    try {
        const formData = new FormData();
        formData.append('file', selectedFile);
        
        const response = await fetch(`${API_BASE_URL}/upload-analyze`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (result.success) {
            document.getElementById('summaryContent').textContent = result.summary;
            document.getElementById('issuesContent').textContent = result.issues;
            document.getElementById('analysisResults').style.display = 'block';
            showSuccess('Analysis completed successfully!');
        } else {
            showError(result.error || 'Analysis failed');
        }
    } catch (error) {
        showError(`Error: ${error.message}`);
        console.error('Analyze error:', error);
    } finally {
        showLoading(false);
    }
}

// Query File Function
async function queryFile(question) {
    showLoading(true);
    hideMessages();
    
    try {
        const formData = new FormData();
        formData.append('file', selectedFile);
        formData.append('question', question);
        
        const response = await fetch(`${API_BASE_URL}/query`, {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        
        if (result.success) {
            document.getElementById('questionContent').textContent = result.question;
            document.getElementById('answerContent').textContent = result.answer;
            document.getElementById('queryResults').style.display = 'block';
            showSuccess('Query completed successfully!');
        } else {
            showError(result.error || 'Query failed');
        }
    } catch (error) {
        showError(`Error: ${error.message}`);
        console.error('Query error:', error);
    } finally {
        showLoading(false);
    }
}

// Utility Functions
function showLoading(show) {
    loadingSpinner.style.display = show ? 'flex' : 'none';
}

function showError(message) {
    errorMessage.textContent = `❌ ${message}`;
    errorMessage.style.display = 'block';
}

function showSuccess(message) {
    successMessage.textContent = `✅ ${message}`;
    successMessage.style.display = 'block';
    setTimeout(() => {
        successMessage.style.display = 'none';
    }, 3000);
}

function hideMessages() {
    errorMessage.style.display = 'none';
    successMessage.style.display = 'none';
}

// Check API Health on Load
window.addEventListener('load', async () => {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (!response.ok) {
            showError('Could not connect to server. Make sure backend is running on port 8000');
        }
    } catch (error) {
        showError('Could not connect to server. Make sure backend is running on http://localhost:8000');
        console.error('Health check error:', error);
    }
});
