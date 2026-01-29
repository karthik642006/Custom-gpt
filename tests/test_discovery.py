import pytest
from unittest.mock import MagicMock, patch
from aidc.discovery.trac import TracDiscovery

@patch('requests.get')
def test_fetch_tickets(mock_get):
    # Mock CSV response with BOM
    mock_content = b'\xef\xbb\xbfid,Summary,Component,Status,Type,Description\n1,Test Summary,Docs,new,Bug,Test Desc'
    mock_get.return_value.content = mock_content
    mock_get.return_value.status_code = 200

    discovery = TracDiscovery()
    tickets = discovery.fetch_tickets()

    assert len(tickets) == 1
    assert tickets[0].id == 1
    assert tickets[0].summary == "Test Summary"
    assert tickets[0].description == "Test Desc"
