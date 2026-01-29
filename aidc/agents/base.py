from pydantic import BaseModel
from typing import Optional

class AgentResponse(BaseModel):
    thought: str
    output: str

class BaseAgent:
    def __init__(self, model: str = "gpt-4"):
        self.model = model

    def call_llm(self, prompt: str) -> str:
        import os
        from openai import OpenAI

        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            print(f"--- [MOCK] Calling LLM ({self.model}) ---")
            return f"Mock response for prompt: {prompt[:50]}..."

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a Django Core contributor system."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
