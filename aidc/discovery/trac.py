import csv
import io
import requests
from typing import List, Optional
from pydantic import BaseModel

class Ticket(BaseModel):
    id: int
    summary: str
    component: str
    status: str
    type: str
    description: str
    url: str

class TracDiscovery:
    BASE_URL = "https://code.djangoproject.com/query"

    def fetch_tickets(self, easy_only: bool = True, status: Optional[List[str]] = None) -> List[Ticket]:
        if status is None:
            status = ["new", "assigned", "reopened"]

        params = {
            "order": "priority",
            "desc": "1",
            "col": ["id", "summary", "component", "status", "type", "description"],
            "format": "csv"
        }

        if easy_only:
            params["easy"] = "1"

        # Requests handles multiple values for the same key if we pass a list
        # but Trac might expect multiple status=... parameters.
        # Let's build the URL manually to be sure or use a list in params.

        query_params = []
        for s in status:
            query_params.append(f"status={s}")
        for k, v in params.items():
            if k == "col":
                for col in v:
                    query_params.append(f"col={col}")
            else:
                query_params.append(f"{k}={v}")

        url = f"{self.BASE_URL}?{'&'.join(query_params)}"

        response = requests.get(url)
        response.raise_for_status()

        # Trac returns CSV with UTF-8 BOM
        content = response.content.decode("utf-8-sig")

        tickets = []
        f = io.StringIO(content)
        reader = csv.DictReader(f)
        for row in reader:
            tickets.append(Ticket(
                id=int(row["id"]),
                summary=row["Summary"],
                component=row["Component"],
                status=row["Status"],
                type=row["Type"],
                description=row["Description"],
                url=f"https://code.djangoproject.com/ticket/{row['id']}"
            ))

        return tickets

if __name__ == "__main__":
    discovery = TracDiscovery()
    tickets = discovery.fetch_tickets(easy_only=True)
    for ticket in tickets[:5]:
        print(f"#{ticket.id}: {ticket.summary} ({ticket.component})")
