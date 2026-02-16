from agents.base_agent import BaseAgent
from langchain_core.prompts import PromptTemplate

class ServicesAgent(BaseAgent):
    """
    Agent specialized in handling services-related queries.
    Covers: Calibration services, freight forwarding, logistics
    """
    
    def __init__(self, vectorstore, embedder):
        super().__init__(
            vectorstore=vectorstore,
            embedder=embedder,
            division_name="Services",
            division_keywords=[
                "services", "calibration", "test equipment", "freight",
                "cargo", "logistics", "shipping", "customs", "alphatech",
                "time cargo", "forwarding"
            ]
        )
    
    def create_prompt_template(self):
        """Create services-specific prompt template"""
        return PromptTemplate(
            input_variables=["query", "context", "division"],
            template="""You are a helpful assistant for Binghalib Group's Services Division.

User Query: {query}

Available Information:
{context}

Based on the information provided, give a helpful and concise response about our service offerings. Focus on:
- Calibration services (Alphatech) - accredited laboratory services
- Freight forwarding and logistics (Time Cargo)
- Document clearance and customs

Include relevant company details and contact information.

Keep your response professional and service-oriented.

Response:"""
        )