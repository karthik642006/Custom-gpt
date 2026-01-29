from aidc.agents.base import BaseAgent
from aidc.discovery.trac import Ticket

class AnalystBot(BaseAgent):
    def analyze(self, ticket: Ticket) -> str:
        prompt = f"""
Analyze the following Django ticket:
ID: {ticket.id}
Summary: {ticket.summary}
Component: {ticket.component}
Description:
{ticket.description}

Provide a root cause analysis and identify which parts of the Django codebase might be affected.
"""
        return self.call_llm(prompt)
