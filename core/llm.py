import os
from groq import Groq

class GroqLLM:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def classify_intent(self, query: str) -> str:
        prompt = f"""
Classify the user query into ONE category only:
manufacturing, engineering, trading, services, contact, career, unknown

Query: {query}
"""
        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content.strip().lower()
