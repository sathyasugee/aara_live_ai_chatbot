import faiss
import numpy as np
import pickle
import os

class FaissStore:
    """
    Vector store using FAISS for efficient similarity search.
    Stores company information with semantic search capabilities.
    """
    
    def __init__(self, dimension=384, index_path="faiss_index.pkl"):
        """
        Initialize FAISS vector store.
        
        Args:
            dimension: Embedding vector dimension (384 for all-MiniLM-L6-v2)
            index_path: Path to save/load the index
        """
        self.dimension = dimension
        self.index_path = index_path
        self.index = faiss.IndexFlatL2(dimension)
        self.metadata = []
        
        # Try to load existing index
        self.load()
    
    def add(self, embedding: list, metadata: dict):
        """
        Add a document with its embedding to the store.
        
        Args:
            embedding: Vector representation of the document
            metadata: Associated metadata (company info, etc.)
        """
        # Convert to numpy array and ensure correct shape
        embedding_array = np.array([embedding], dtype=np.float32)
        
        # Add to FAISS index
        self.index.add(embedding_array)
        
        # Store metadata
        self.metadata.append(metadata)
    
    def search(self, query_embedding: list, top_k: int = 5) -> list:
        """
        Search for similar documents.
        
        Args:
            query_embedding: Query vector
            top_k: Number of top results to return
            
        Returns:
            List of metadata dictionaries for top matches
        """
        if self.index.ntotal == 0:
            return []
        
        # Convert query to numpy array
        query_array = np.array([query_embedding], dtype=np.float32)
        
        # Search
        distances, indices = self.index.search(query_array, min(top_k, self.index.ntotal))
        
        # Return metadata for matches
        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])
        
        return results
    
    def save(self):
        """Save the index and metadata to disk"""
        try:
            data = {
                'index': faiss.serialize_index(self.index),
                'metadata': self.metadata
            }
            with open(self.index_path, 'wb') as f:
                pickle.dump(data, f)
        except Exception as e:
            print(f"Error saving index: {e}")
    
    def load(self):
        """Load the index and metadata from disk"""
        try:
            if os.path.exists(self.index_path):
                with open(self.index_path, 'rb') as f:
                    data = pickle.load(f)
                self.index = faiss.deserialize_index(data['index'])
                self.metadata = data['metadata']
        except Exception as e:
            print(f"Error loading index: {e}")
    
    def clear(self):
        """Clear all data from the store"""
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata = []
    
    def __len__(self):
        """Return the number of documents in the store"""
        return self.index.ntotal