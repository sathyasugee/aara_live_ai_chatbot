from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """
    Base class for all division-specific agents.
    Provides common functionality for query handling and response generation.
    """
    
    def __init__(self, vectorstore, embedder, division_name, division_keywords):
        """
        Initialize the base agent.
        
        Args:
            vectorstore: FAISS vector store instance
            embedder: Text embedding instance
            division_name: Name of the division (e.g., "Manufacturing")
            division_keywords: List of keywords specific to this division
        """
        self.vectorstore = vectorstore
        self.embedder = embedder
        self.division_name = division_name
        self.division_keywords = division_keywords
        
        # Initialize LLM with updated model
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.3,
            max_tokens=500
        )
        
        # Create division-specific prompt template
        self.prompt_template = self.create_prompt_template()
    
    @abstractmethod
    def create_prompt_template(self):
        """
        Create a division-specific prompt template.
        Must be implemented by subclasses.
        """
        pass
    
    def handle(self, query: str):
        """
        Handle user query and return relevant results.
        
        Args:
            query: User's question
            
        Returns:
            List of relevant company/service information
        """
        # Embed the query
        query_embedding = self.embedder.embed(query)
        
        # Search vector store
        results = self.vectorstore.search(query_embedding, top_k=5)
        
        # Filter results by division
        filtered_results = [
            r for r in results 
            if r.get('division', '').lower() == self.division_name.lower()
        ]
        
        # If no results in this division, return empty
        if not filtered_results:
            return []
        
        # Return top 3 most relevant results
        return filtered_results[:3]
    
    def generate_response(self, query: str, context: list) -> str:
        """
        Generate a natural language response using LLM.
        
        Args:
            query: User's question
            context: List of relevant documents/results
            
        Returns:
            Generated response text
        """
        if not context:
            return ""
        
        # Format context for LLM
        context_text = "\n\n".join([
            f"Company: {c['name']}\n"
            f"Specialization: {c['specialization']}\n"
            f"Description: {c['description']}\n"
            f"Website: {c['website']}\n"
            f"Email: {c['email']}\n"
            f"Phone: {c['phone']}"
            for c in context
        ])
        
        # Generate response
        chain = self.prompt_template | self.llm
        response = chain.invoke({
            "query": query,
            "context": context_text,
            "division": self.division_name
        })
        
        return response.content