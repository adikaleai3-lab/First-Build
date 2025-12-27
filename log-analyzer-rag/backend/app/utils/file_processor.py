"""File processing utilities for various file formats"""
import os
import PyPDF2
from docx import Document
from xml.etree import ElementTree as ET
import json
from pathlib import Path


class FileProcessor:
    """Process different file formats and extract text"""

    @staticmethod
    def process_file(file_path: str) -> str:
        """
        Process file based on extension and extract text
        
        Args:
            file_path: Path to the file
            
        Returns:
            Extracted text content
        """
        file_ext = Path(file_path).suffix.lower()
        
        if file_ext == '.pdf':
            return FileProcessor._read_pdf(file_path)
        elif file_ext == '.xml':
            return FileProcessor._read_xml(file_path)
        elif file_ext == '.docx':
            return FileProcessor._read_docx(file_path)
        elif file_ext == '.json':
            return FileProcessor._read_json(file_path)
        else:
            # Default: treat as plain text
            return FileProcessor._read_text(file_path)

    @staticmethod
    def _read_pdf(file_path: str) -> str:
        """Extract text from PDF file"""
        try:
            text = ""
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += f"\n--- Page {page_num + 1} ---\n"
                    text += page.extract_text()
            return text
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

    @staticmethod
    def _read_xml(file_path: str) -> str:
        """Extract text from XML file"""
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            return FileProcessor._xml_to_string(root)
        except Exception as e:
            return f"Error reading XML: {str(e)}"

    @staticmethod
    def _xml_to_string(element, level=0) -> str:
        """Convert XML element to readable string"""
        text = ""
        indent = "  " * level
        
        if element.text and element.text.strip():
            text += f"{indent}{element.tag}: {element.text.strip()}\n"
        else:
            text += f"{indent}{element.tag}\n"
        
        for key, value in element.attrib.items():
            text += f"{indent}  @{key}: {value}\n"
        
        for child in element:
            text += FileProcessor._xml_to_string(child, level + 1)
        
        return text

    @staticmethod
    def _read_docx(file_path: str) -> str:
        """Extract text from DOCX file"""
        try:
            doc = Document(file_path)
            text = ""
            for para in doc.paragraphs:
                text += para.text + "\n"
            for table in doc.tables:
                for row in table.rows:
                    for cell in row.cells:
                        text += cell.text + " | "
                    text += "\n"
            return text
        except Exception as e:
            return f"Error reading DOCX: {str(e)}"

    @staticmethod
    def _read_json(file_path: str) -> str:
        """Extract text from JSON file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            return json.dumps(data, indent=2)
        except Exception as e:
            return f"Error reading JSON: {str(e)}"

    @staticmethod
    def _read_text(file_path: str) -> str:
        """Extract text from plain text file (logs, txt, etc.)"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                return file.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"
