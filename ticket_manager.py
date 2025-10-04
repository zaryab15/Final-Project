from typing import List
from data_store import DataStore

class Ticket:
    """Represents a support ticket."""

    def __init__(self, ticket_id: str, name: str, issue: str) -> None:
        self.id: str = ticket_id
        self.name: str = name
        self.issue: str = issue
        self.status: str = "Open"

    def mark_resolved(self) -> None:
        self.status = "Resolved"

class TicketManager:
    """Handles creation, viewing, and updating of tickets."""

    def __init__(self) -> None:
        self.data_store: DataStore[Ticket] = DataStore('TKT')

    def create_ticket(self, name: str, issue: str) -> Ticket:
        ticket_id: str = self.data_store.get_next_id()
        ticket = Ticket(ticket_id, name, issue)
        self.data_store.add_item(ticket)
        return ticket

    def view_tickets(self) -> List[Ticket]:
        return self.data_store.get_all_items()

    def resolve_ticket(self, ticket_id: str) -> str:
        for ticket in self.data_store.get_all_items():
            if ticket.id == ticket_id:
                if ticket.status == "Resolved":
                    return f"Ticket {ticket_id} is already resolved."
                ticket.mark_resolved()
                return f"Ticket {ticket_id} marked as resolved."
        return f"Ticket {ticket_id} not found."