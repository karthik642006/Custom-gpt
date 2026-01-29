from aidc.agents.base import BaseAgent

class CodeBot(BaseAgent):
    def implement_fix(self, strategy: str) -> str:
        prompt = f"""
Based on the following strategy, generate the actual code changes and tests:
{strategy}

Format your output as a series of file changes.
"""
        return self.call_llm(prompt)
