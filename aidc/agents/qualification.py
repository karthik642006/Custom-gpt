from aidc.discovery.trac import Ticket

class QualificationBot:
    def score_ticket(self, ticket: Ticket) -> float:
        score = 0.5  # Base score

        # Component-based scoring
        high_risk_components = ["Database layer", "Migrations", "Core (Other)", "Core (URLs)"]
        low_risk_components = ["Documentation", "Tests", "Testing framework", "contrib.admindocs"]

        if any(comp in ticket.component for comp in low_risk_components):
            score += 0.3
        elif any(comp in ticket.component for comp in high_risk_components):
            score -= 0.3

        # Type-based scoring
        if ticket.type == "Cleanup/optimization":
            score += 0.2
        elif ticket.type == "New feature":
            score -= 0.4
        elif ticket.type == "Bug":
            score += 0.1 # Small bugs are okay

        # Summary-based scoring
        easy_keywords = ["typo", "clarify", "documentation", "doc", "fix typo", "improve"]
        hard_keywords = ["refactor", "performance", "bottleneck", "race condition", "deadlock"]

        summary_lower = ticket.summary.lower()
        if any(kw in summary_lower for kw in easy_keywords):
            score += 0.2
        if any(kw in summary_lower for kw in hard_keywords):
            score -= 0.3

        # Ensure score is between 0 and 1
        return max(0.0, min(1.0, score))

if __name__ == "__main__":
    bot = QualificationBot()
    # Mock some tickets
    t1 = Ticket(id=1, summary="Fix typo in README", component="Documentation", status="new", type="Cleanup", description="", url="")
    t2 = Ticket(id=2, summary="Refactor ORM migrations", component="Migrations", status="new", type="New feature", description="", url="")

    print(f"Ticket 1 score: {bot.score_ticket(t1)}")
    print(f"Ticket 2 score: {bot.score_ticket(t2)}")
