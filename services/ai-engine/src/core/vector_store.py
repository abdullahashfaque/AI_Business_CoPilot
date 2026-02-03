import faiss
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_huggingface import HuggingFaceEmbeddings
from typing import List, Dict, Any
from src.core.config import settings
import os
import pickle

class VectorStoreService:
    def __init__(self):
        # Initialize Embeddings (Free, Local)
        self.embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)
        
        # Initialize FAISS (In-Memory with Disk Persistance)
        self.persist_path = settings.CHROMA_DB_DIR # Reusing config var for path
        self.index_file = os.path.join(self.persist_path, "index.faiss")
        self.pkl_file = os.path.join(self.persist_path, "index.pkl")

        if os.path.exists(self.index_file) and os.path.exists(self.pkl_file):
             self.vector_db = FAISS.load_local(self.persist_path, self.embeddings, allow_dangerous_deserialization=True)
        else:
             # Create empty FAISS index
             import numpy as np
             # Get embedding dimension (usually 384 for all-MiniLM-L6-v2)
             # We create a dummy embedding to check dimension
             dummy_emb = self.embeddings.embed_query("test")
             dim = len(dummy_emb)
             
             index = faiss.IndexFlatL2(dim)
             self.vector_db = FAISS(
                embedding_function=self.embeddings,
                index=index,
                docstore=InMemoryDocstore(),
                index_to_docstore_id={}
             )
        
        # Text Splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=200,
            chunk_overlap=15,
            length_function=len,
        )

    def save_local(self):
        """Save FAISS index to disk"""
        if not os.path.exists(self.persist_path):
            os.makedirs(self.persist_path)
        self.vector_db.save_local(self.persist_path)

    async def add_document(self, text: str, metadata: Dict[str, Any]):
        """
        Split text, create embeddings, and store in FAISS.
        """
        # Split text into chunks
        texts = self.text_splitter.split_text(text)
        
        # Prepare metadata for each chunk
        metadatas = [metadata for _ in texts]
        
        # Add to FAISS
        self.vector_db.add_texts(texts=texts, metadatas=metadatas)
        
        # Persist to disk
        self.save_local()
        
        return {"chunks_added": len(texts)}

    async def search(self, query: str, k: int = 5):
        """
        Semantic search for relevant documents.
        """
        results = self.vector_db.similarity_search(query, k=k)
        return [
            {"content": doc.page_content, "metadata": doc.metadata}
            for doc in results
        ]

# Singleton instance
vector_store = VectorStoreService()
