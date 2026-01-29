from aidc.agents.base import BaseAgent

class SolverBot(BaseAgent):
    def propose_fix(self, analysis: str) -> str:
        prompt = f"""
Based on the following analysis, propose a fix strategy:
{analysis}

The strategy should include:
1. File changes
2. Test strategy
3. Edge cases to consider
"""
        return self.call_llm(prompt)
