from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

class Orchestrator:
    """
    Intelligent routing system that classifies user queries and directs them
    to the appropriate division-specific agent.
    """

    def __init__(self):
        # Use the current supported Groq model
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0.1,  # Low temperature for consistent routing
            max_tokens=50
        )

        self.prompt_template = PromptTemplate(
            input_variables=["query"],
            template="""You are a query classifier for Binghalib Group, a multi-division company.

Classify the following user query into ONE of these categories based on keywords and intent:

MANUFACTURING: Queries about control valves, switchgear manufacturing, windows, doors, uPVC, flyscreens, blinds, VBG Intech, TAMCO, Rolli, Btech Switchgear, manufacturing processes, production

ENGINEERING: Queries about electrical contracting, building management systems (BMS), automation, industrial communication, control systems, electrical projects, Binghalib Tech

TRADING: Queries about buying/purchasing switchgear components, electrical materials, trading products, distributors, suppliers, MEM, Binghalib Trading

SERVICES: Queries about calibration, test equipment services, freight forwarding, cargo, logistics, shipping, customs clearance, Alphatech, Time Cargo

CAREER: Queries about jobs, employment, careers, hiring, positions, vacancies, recruitment, CV, resume, join the team

GENERAL: Any other query not fitting the above categories, including greetings, general company info, about Binghalib

User Query: {query}

Classification (respond with ONLY ONE WORD from the categories above):"""
        )

    def route(self, query: str) -> str:
        """
        Classify user query and return the appropriate division.
        
        Args:
            query: User's input question
            
        Returns:
            Division name (manufacturing, engineering, trading, services, career, or general)
        """
        try:
            # First, do keyword-based classification for speed
            query_lower = query.lower()
            
            # Career keywords (highest priority)
            career_keywords = ["job", "career", "hiring", "recruitment", "vacancy", "position", "employ", "cv", "resume"]
            if any(keyword in query_lower for keyword in career_keywords):
                return "career"
            
            # Manufacturing keywords
            manufacturing_keywords = ["valve", "control valve", "switchgear manufact", "upvc", "window", "door", "flyscreen", "blind", "vbg", "tamco", "rolli"]
            if any(keyword in query_lower for keyword in manufacturing_keywords):
                return "manufacturing"
            
            # Engineering keywords
            engineering_keywords = ["electrical contract", "bms", "building management", "automation", "industrial communication", "binghalib tech"]
            if any(keyword in query_lower for keyword in engineering_keywords):
                return "engineering"
            
            # Trading keywords
            trading_keywords = ["trading", "buy", "purchase", "supplier", "distributor", "switchgear component", "mem"]
            if any(keyword in query_lower for keyword in trading_keywords):
                return "trading"
            
            # Services keywords
            services_keywords = ["calibration", "freight", "cargo", "logistics", "shipping", "customs", "alphatech", "time cargo"]
            if any(keyword in query_lower for keyword in services_keywords):
                return "services"
            
            # If no keyword match, use LLM classification
            chain = self.prompt_template | self.llm
            response = chain.invoke({"query": query})
            
            # Extract and validate the classification
            intent = response.content.strip().lower()
            
            # Map variations to standard categories
            intent_mapping = {
                "manufacturing": "manufacturing",
                "engineer": "engineering",
                "engineering": "engineering",
                "trade": "trading",
                "trading": "trading",
                "service": "services",
                "services": "services",
                "career": "career",
                "careers": "career",
                "general": "general"
            }
            
            # Get the standardized intent
            for key, value in intent_mapping.items():
                if key in intent:
                    return value
            
            return "general"
        
        except Exception as e:
            print(f"Error in orchestrator routing: {e}")
            return "general"