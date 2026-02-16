from langchain_community.embeddings import HuggingFaceEmbeddings

class Embedder:
    """
    Handles text embedding using HuggingFace models.
    Converts text into vector representations for semantic search.
    """
    
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize the embedder with a specific model.
        
        Args:
            model_name: HuggingFace model identifier for embeddings
        """
        self.model = HuggingFaceEmbeddings(
            model_name=model_name,
            model_kwargs={'device': 'cpu'},
            encode_kwargs={'normalize_embeddings': True}
        )
    
    def embed(self, text: str) -> list:
        """
        Convert text to embedding vector.
        
        Args:
            text: Input text to embed
            
        Returns:
            List of floats representing the embedding vector
        """
        return self.model.embed_query(text)
    
    def embed_documents(self, texts: list) -> list:
        """
        Convert multiple documents to embedding vectors.
        
        Args:
            texts: List of text strings to embed
            
        Returns:
            List of embedding vectors
        """
        return self.model.embed_documents(texts)