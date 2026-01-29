import pytest
from aidc.discovery.trac import Ticket
from aidc.agents.qualification import QualificationBot

def test_qualification_score_high():
    bot = QualificationBot()
    ticket = Ticket(
        id=123,
        summary="Fix typo in documentation",
        component="Documentation",
        status="new",
        type="Cleanup/optimization",
        description="There is a typo in the index page.",
        url="http://example.com"
    )
    score = bot.score_ticket(ticket)
    assert score > 0.8

def test_qualification_score_low():
    bot = QualificationBot()
    ticket = Ticket(
        id=456,
        summary="Refactor migrations for all database backends",
        component="Migrations",
        status="new",
        type="New feature",
        description="Huge change.",
        url="http://example.com"
    )
    score = bot.score_ticket(ticket)
    assert score < 0.4
