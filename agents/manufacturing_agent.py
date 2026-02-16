from agents.base_agent import BaseAgent
from langchain_core.prompts import PromptTemplate

class ManufacturingAgent(BaseAgent):
    """
    Agent specialized in handling manufacturing-related queries.
    Covers: Control valves, switchgear, windows, doors, flyscreens, blinds
    """
    
    def __init__(self, vectorstore, embedder):
        super().__init__(
            vectorstore=vectorstore,
            embedder=embedder,
            division_name="Manufacturing",
            division_keywords=[
                "valve", "control valve", "switchgear", "manufacturing",
                "upvc", "windows", "doors", "flyscreen", "blinds",
                "vbg", "intech", "tamco", "rolli", "btech"
            ]
        )
    
    def create_prompt_template(self):
        """Create manufacturing-specific prompt template"""
        return PromptTemplate(
            input_variables=["query", "context", "division"],
            template="""You are a helpful assistant for Binghalib Group's Manufacturing Division.

User Query: {query}

Available Information:
{context}

Based on the information provided, give a helpful and concise response about our manufacturing companies and capabilities. Focus on the specific products, services, and contact information that match the user's query.

If the query is about control valves, mention VBG Intech.
If it's about switchgear manufacturing, mention Btech Switchgear or Binghalib Engineering.
If it's about windows/doors, mention TAMCO.
If it's about flyscreens/blinds, mention Rolli International.

Keep your response professional, helpful, and include relevant contact details.

Response:"""
        )