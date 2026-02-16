from agents.base_agent import BaseAgent
from langchain_core.prompts import PromptTemplate

class TradingAgent(BaseAgent):
    """
    Agent specialized in handling trading-related queries.
    Covers: LV switchgear components, electrical materials, test instruments
    """
    
    def __init__(self, vectorstore, embedder):
        super().__init__(
            vectorstore=vectorstore,
            embedder=embedder,
            division_name="Trading",
            division_keywords=[
                "trading", "switchgear", "components", "electrical materials",
                "instruments", "test equipment", "MEM", "binghalib trading",
                "alphatech", "low voltage"
            ]
        )
    
    def create_prompt_template(self):
        """Create trading-specific prompt template"""
        return PromptTemplate(
            input_variables=["query", "context", "division"],
            template="""You are a helpful assistant for Binghalib Group's Trading Division.

User Query: {query}

Available Information:
{context}

Based on the information provided, give a helpful and concise response about our trading companies and products. Focus on:
- Low voltage switchgear components (MEM, Binghalib Trading)
- Test and measurement instruments (Alphatech)
- Electrical materials and equipment

Include relevant company details and contact information.

Keep your response professional and product-focused.

Response:"""
        )