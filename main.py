from ticket_manager import TicketManager


class SupportSystem:
    """Console-based customer support system."""

    def __init__(self):
        self.manager = TicketManager()

    def show_menu(self):
        print(f'\n{"-"*30}\nCustomer Support System\n{"-"*30}')
        print("1. Create a new support ticket")
        print("2. View all tickets")
        print("3. Mark a ticket as resolved")
        print("4. Exit")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Enter your choice (1-4): ")

            if choice == "1":
                name = input("Enter customer name: ").strip()
                issue = input("Enter issue description: ").strip()

                if not name or not issue:
                    print("\nName and issue cannot be empty.")
                    continue

                ticket = self.manager.create_ticket(name, issue)
                print(f"\nTicket created successfully! ID: {ticket.id}")

            elif choice == "2":
                tickets = self.manager.view_tickets()
                if not tickets:
                    print("\nNo tickets found.")
                else:
                    print(f'\n{"-"*30}\nAll Tickets\n{"-"*30}')
                    for t in tickets:
                        print(
                            f"ID: {t.id} | Name: {t.name} | Issue: {t.issue} | Status: {t.status}"
                        )

            elif choice == "3":
                ticket_id = input("Enter Ticket ID to resolve: ")
                message = self.manager.resolve_ticket(ticket_id)
                print(f'\n{message}')

            elif choice == "4":
                print("\nExiting system. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    SupportSystem().run()
