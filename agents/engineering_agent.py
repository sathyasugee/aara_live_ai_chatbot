from agents.base_agent import BaseAgent
from langchain_core.prompts import PromptTemplate

class EngineeringAgent(BaseAgent):
    """
    Agent specialized in handling engineering-related queries.
    Covers: Electrical contracting, BMS, automation, industrial communication
    """
    
    def __init__(self, vectorstore, embedder):
        super().__init__(
            vectorstore=vectorstore,
            embedder=embedder,
            division_name="Engineering",
            division_keywords=[
                "engineering", "electrical", "contracting", "BMS",
                "building management", "automation", "industrial communication",
                "binghalib tech", "control system"
            ]
        )
    
    def create_prompt_template(self):
        """Create engineering-specific prompt template"""
        return PromptTemplate(
            input_variables=["query", "context", "division"],
            template="""You are a helpful assistant for Binghalib Group's Engineering Division.

User Query: {query}

Available Information:
{context}

Based on the information provided, give a helpful and concise response about our engineering services and capabilities. Focus on:
- Electrical contracting projects
- Building Management Systems (BMS)
- Industrial automation and control systems
- Industrial communication solutions

Mention Binghalib Tech as our main engineering company and include relevant contact details.

Keep your response professional, helpful, and technical when appropriate.

Response:"""
        )