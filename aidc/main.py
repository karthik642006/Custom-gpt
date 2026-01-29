import os
from aidc.discovery.trac import TracDiscovery
from aidc.agents.qualification import QualificationBot
from aidc.agents.analyst import AnalystBot
from aidc.agents.solver import SolverBot
from aidc.agents.code_bot import CodeBot
from aidc.tools.sandbox import Sandbox
from aidc.tools.git_manager import GitManager

class AIDCOrchestrator:
    def __init__(self):
        self.discovery = TracDiscovery()
        self.qualification_bot = QualificationBot()
        self.analyst = AnalystBot()
        self.solver = SolverBot()
        self.code_bot = CodeBot()
        self.sandbox = Sandbox()

    def run(self):
        print("--- Starting AIDC Loop ---")

        # 1. Discovery
        print("Discovering tickets...")
        tickets = self.discovery.fetch_tickets(easy_only=True)
        print(f"Found {len(tickets)} easy tickets.")

        # 2. Qualification
        qualified_tickets = []
        for ticket in tickets:
            score = self.qualification_bot.score_ticket(ticket)
            if score > 0.7:
                qualified_tickets.append((ticket, score))

        qualified_tickets.sort(key=lambda x: x[1], reverse=True)
        print(f"Qualified {len(qualified_tickets)} tickets (score > 0.7).")

        if not qualified_tickets:
            print("No highly qualified tickets found. Exiting.")
            return

        # Process the best ticket
        best_ticket, score = qualified_tickets[0]
        print(f"Processing Ticket #{best_ticket.id}: {best_ticket.summary} (Score: {score})")

        # 3. Analysis
        print("Analyzing bug...")
        analysis = self.analyst.analyze(best_ticket)
        print("Analysis complete.")

        # 4. Solution Design
        print("Designing solution...")
        strategy = self.solver.propose_fix(analysis)
        print("Solution strategy designed.")

        # 5. Implementation
        print("Generating code changes...")
        implementation = self.code_bot.implement_fix(strategy)
        print("Implementation generated.")

        # 6. Sandbox & Testing
        # self.sandbox.setup()
        # self.sandbox.apply_patch(implementation)
        # results = self.sandbox.run_tests()
        # print(f"Test results: {results}")

        # 7. Git & PR
        # git = GitManager(self.sandbox.work_dir)
        # git.create_branch(f"fix-ticket-{best_ticket.id}")
        # git.commit_changes(f"Fix #{best_ticket.id}: {best_ticket.summary}")
        # git.open_pull_request(title=f"Fix #{best_ticket.id}", body=implementation)

        print("--- AIDC Loop Finished ---")

if __name__ == "__main__":
    orchestrator = AIDCOrchestrator()
    orchestrator.run()
