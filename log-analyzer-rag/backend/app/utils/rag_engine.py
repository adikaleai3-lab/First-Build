"""RAG Engine using LangChain and Ollama"""
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
import os


class RAGEngine:
    """RAG Engine for document processing and querying using Ollama"""

    def __init__(self, model_name: str = "mistral", embedding_model: str = "nomic-embed-text"):
        """
        Initialize RAG Engine
        
        Args:
            model_name: Name of the Ollama model to use
            embedding_model: Name of the embedding model
        """
        self.model_name = model_name
        self.embedding_model = embedding_model
        
        try:
            self.llm = Ollama(model=model_name, temperature=0.1)
            self.embeddings = OllamaEmbeddings(model=embedding_model)
            self.vector_store = None
        except Exception as e:
            print(f"Warning: Could not initialize Ollama: {e}")
            self.llm = None
            self.embeddings = None

    def process_document(self, text: str, chunk_size: int = 500, chunk_overlap: int = 50):
        """
        Process document and create vector store
        
        Args:
            text: Document text to process
            chunk_size: Size of text chunks
            chunk_overlap: Overlap between chunks
        """
        # Split text into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = text_splitter.split_text(text)
        
        if not chunks:
            return False
        
        try:
            # Create vector store from chunks
            self.vector_store = FAISS.from_texts(
                texts=chunks,
                embedding=self.embeddings
            )
            return True
        except Exception as e:
            print(f"Error creating vector store: {e}")
            return False

    def _query_llm(self, question: str) -> str:
        """
        Query the LLM with context from the vector store
        
        Args:
            question: Question to ask
            
        Returns:
            Answer from the LLM
        """
        if not self.vector_store or not self.llm:
            return "Error: Vector store or LLM not initialized"

        try:
            # Retrieve relevant documents
            docs = self.vector_store.similarity_search(question, k=5)
            context = "\n".join([doc.page_content for doc in docs])
            
            # Create prompt with context
            prompt = f"""Based on the following context, answer the question:

Context:
{context}

Question: {question}

Answer:"""
            
            # Get response from LLM
            result = self.llm(prompt)
            return result
        except Exception as e:
            return f"Error querying document: {str(e)}"

    def analyze_issues(self) -> str:
        """
        Analyze the document for issues
        
        Returns:
            Summary of issues found
        """
        return self._query_llm(
            "Identify and summarize all errors, warnings, exceptions, failures, "
            "and critical issues in this document. List each issue with its severity level."
        )

    def get_summary(self) -> str:
        """
        Get a general summary of the document
        
        Returns:
            Summary of the document
        """
        return self._query_llm(
            "Provide a comprehensive summary of this document in 3-5 sentences."
        )

    def query(self, question: str) -> str:
        """
        Query the document with a custom question
        
        Args:
            question: Question to ask about the document
            
        Returns:
            Answer from the document
        """
        return self._query_llm(question)
