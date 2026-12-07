from models.customer import customer_from_dict  # JSON customer data rebuild helper.
from models.interaction import Interaction  # Interaction model import.
from models.followup import FollowUp  # Follow-up model import.
from models.complaint import Complaint  # Complaint model import.
from modules.customer_manager import CustomerManager  # Customer CRUD manager.
from modules.interaction_manager import InteractionManager  # Communications manager.
from modules.followup_manager import FollowUpManager  # Follow-up manager.
from modules.complaint_manager import ComplaintManager  # Complaint manager.
from modules.report_manager import ReportManager  # Summary report manager.
from utilities.file_handler import load_records, save_json  # JSON persistence helpers.
from utilities.auth import setup_or_login  # Local login function.
from utilities.exceptions import CustomerNotFoundError, DuplicateCustomerError  # Expected custom errors.


def display(records):  # Reusable output function for record lists.
    if not records:  # List empty case.
        print("No records found")  # Empty message.
    for record in records:  # Each record iterate.
        print(record)  # __str__ automatically called.


def customer_details():  # Input customer fields.
    name = input("Name: ")  # Customer name.
    email = input("Email: ")  # Customer email.
    phone = input("Phone: ")  # Customer mobile.
    category = input("Category (Regular/Premium/VIP): ")  # Customer category.
    return name, email, phone, category  # All values tuple return.


class CRM:  # Main application: managers coordinate chestundi.
    def __init__(self):  # Startup: saved objects load.
        self.customers = CustomerManager(load_records("customers.json", customer_from_dict))  # Customers rebuild and manager initialize.
        self.interactions = InteractionManager(load_records("interactions.json", lambda r: Interaction(**r)), self.customers)  # ** dictionary unpacking to model constructor.
        self.followups = FollowUpManager(load_records("followups.json", lambda r: FollowUp(**r)), self.customers)  # Follow-up objects restore.
        self.complaints = ComplaintManager(load_records("complaints.json", lambda r: Complaint(**r)), self.customers)  # Complaints restore.
        self.reports = ReportManager(self.customers, self.interactions, self.followups, self.complaints)  # Report manager connects all.


    def save(self):  # Four JSON files save method.
        save_json("customers.json", [c.to_dict() for c in self.customers.all()])  # Customers convert to dictionaries.
        save_json("interactions.json", [r.to_dict() for r in self.interactions.records])  # Interactions save.
        save_json("followups.json", [r.to_dict() for r in self.followups.records])  # Follow-ups save.
        save_json("complaints.json", [r.to_dict() for r in self.complaints.records])  # Complaints save.


    def delete_customer(self, customer_id):  # Customer and linked records delete.
        self.customers.find(customer_id)  # Customer exists verify.
        self.customers.delete(customer_id)  # Delete customer from manager.
        for manager in (self.interactions, self.followups, self.complaints):  # Linked managers loop.
            manager.records[:] = [r for r in manager.records if r.customer_id != customer_id]  # Remove associated records; slice assignment keeps same list.


    def customer_menu(self):  # Customer management submenu.
        print("\n1. Add Customer\n2. View All\n3. Update\n4. Delete\n5. Search\n6. Back")  # Submenu choices.
        choice = input("Choice: ")  # User selection.
        if choice == "1":  # Add.
            print("Created:", self.customers.add(*customer_details()))  # Tuple unpacking into add method.
            self.save()  # Save successful mutation.
        elif choice == "2":  # View all.
            display(self.customers.all())  # Sorted list display.
        elif choice == "3":  # Update.
            customer_id = input("Customer ID: ").strip()  # Exact ID input.
            self.customers.find(customer_id)  # Check before asking details.
            self.customers.update(customer_id, *customer_details())  # Update details category.
            self.save()  # Save mutation.
            print("Customer updated")  # Confirmation.
        elif choice == "4":  # Delete.
            customer_id = input("Customer ID: ").strip()  # ID input.
            print(self.customers.find(customer_id))  # Show target record.
            if input("Delete customer AND linked history? (y/n): ").lower() == "y":  # Explicit delete confirmation.
                self.delete_customer(customer_id)  # Cascade delete.
                self.save()  # Persist deletion.
                print("Customer and linked records deleted")  # Success message.
        elif choice == "5":  # Search.
            display(self.customers.search(input("ID, name or phone: ")))  # Search and display results.
        elif choice != "6":  # Back option except invalid.
            print("Invalid choice")  # Error message.


    def interaction_menu(self):  # Communication submenu.
        print("\n1. Record Interaction\n2. View Customer History\n3. Back")  # Menu options.
        choice = input("Choice: ")  # Input choice.
        if choice == "1":  # Add communication.
            customer_id = input("Customer ID: ").strip()  # Related customer.
            kind = input("Type (Call/Email/Meeting/Feedback): ")  # Interaction type.
            description = input("Description: ")  # Conversation details.
            print("Recorded:", self.interactions.add(customer_id, kind, description))  # Create record.
            self.save()  # Persist.
        elif choice == "2":  # History.
            display(self.interactions.history(input("Customer ID: ").strip()))  # Show matching records.
        elif choice != "3":  # Invalid option.
            print("Invalid choice")  # Error.


    def followup_menu(self):  # Follow-up submenu.
        print("\n1. Schedule Follow-up\n2. Pending Follow-ups\n3. Mark Completed\n4. View All\n5. Back")  # Choices.
        choice = input("Choice: ")  # Input.
        if choice == "1":  # Schedule.
            customer_id = input("Customer ID: ").strip()  # Related customer ID.
            due_date = input("Date (YYYY-MM-DD): ")  # Date.
            description = input("Description: ")  # Task details.
            print("Scheduled:", self.followups.schedule(customer_id, due_date, description))  # Create follow-up.
            self.save()  # Persist.
        elif choice == "2":  # Pending list.
            display(self.followups.pending())  # Sorted pending tasks.
        elif choice == "3":  # Complete.
            self.followups.complete(input("Follow-up ID: ").strip())  # Status change.
            self.save()  # Persist.
            print("Follow-up completed")  # Success.
        elif choice == "4":  # All follow-ups.
            display(self.followups.records)  # Show all tasks.
        elif choice != "5":  # Invalid choice.
            print("Invalid choice")  # Error.


    def complaint_menu(self):  # Complaint submenu.
        print("\n1. Register Complaint\n2. Update Status\n3. Pending\n4. Resolved\n5. All Complaints\n6. Back")  # Menu.
        choice = input("Choice: ")  # Choice.
        if choice == "1":  # Register complaint.
            customer_id = input("Customer ID: ").strip()  # Customer ID.
            description = input("Description: ")  # Complaint.
            priority = input("Priority (Low/Medium/High): ")  # Priority.
            print("Registered:", self.complaints.register(customer_id, description, priority))  # Complaint object create.
            self.save()  # Persist.
        elif choice == "2":  # Change status.
            complaint_id = input("Complaint ID: ").strip()  # Identify complaint.
            status = input("Status (Pending/In Progress/Resolved): ")  # New status.
            self.complaints.update_status(complaint_id, status)  # Update.
            self.save()  # Persist.
            print("Complaint updated")  # Confirmation.
        elif choice == "3":  # Pending.
            display(self.complaints.by_status("Pending"))  # Show pending list.
        elif choice == "4":  # Resolved.
            display(self.complaints.by_status("Resolved"))  # Show resolved list.
        elif choice == "5":  # All.
            display(self.complaints.records)  # Show full complaint list.
        elif choice != "6":  # Invalid.
            print("Invalid choice")  # Error.


    def report_menu(self):  # Reports submenu.
        print("\n1. Customer Summary\n2. Customer Interaction Report\n3. Pending Follow-ups\n4. Complaint Report\n5. Back")  # Report choices.
        choice = input("Choice: ")  # Read selection.
        if choice == "1":  # Category summary.
            self.reports.summary()  # Print customer counts.
        elif choice == "2":  # Interaction report.
            display(self.interactions.history(input("Customer ID: ").strip()))  # Selected history.
        elif choice == "3":  # Pending follow-up report.
            display(self.followups.pending())  # Pending tasks.
        elif choice == "4":  # Complaint report.
            self.reports.complaint_summary()  # Status and priority counts.
        elif choice != "5":  # Incorrect option.
            print("Invalid choice")  # Error.


    def menu(self):  # Main application menu loop.
        actions = {"1": self.customer_menu, "2": self.interaction_menu, "3": self.followup_menu, "4": self.complaint_menu, "6": self.report_menu}  # Menu choice -> method mapping.
        while True:  # Continue until exit/logout.
            print("\n===== CUSTOMER RELATIONSHIP MANAGEMENT =====\n1. Customer Management\n2. Interaction Management\n3. Follow-up Management\n4. Complaint Management\n5. Search Customer\n6. Customer Reports\n7. Save Data\n8. Exit\n9. Logout")  # Main menu; 9 added for logout.
            choice = input("Enter choice: ").strip()  # Read menu choice.
            try:  # Expected input errors handle.
                if choice in actions:  # Submenu option check.
                    actions[choice]()  # Dictionary value function call.
                elif choice == "5":  # Direct customer search.
                    display(self.customers.search(input("ID, name or phone: ")))  # Search results.
                elif choice == "7":  # Manual save.
                    self.save()  # Persist all records.
                    print("Data saved")  # Confirmation.
                elif choice in ("8", "9"):  # Exit or logout.
                    self.save()  # Save before leaving.
                    return choice == "8"  # True means program exit; False means logout.
                else:  # Invalid menu option.
                    print("Invalid choice")  # Error message.
            except (ValueError, TypeError, CustomerNotFoundError, DuplicateCustomerError) as error:  # Invalid inputs/custom exceptions catch.
                print("Error:", error)  # Display error without app crash.


def run():  # Entry point and login loop.
    try:  # File/system errors top-level handle.
        while True:  # Loop for login/logout.
            print("\n===== CRM LOGIN =====")  # Login header.
            if input("1. Setup/Login  2. Exit: ").strip() != "1":  # Choosing exit stops app.
                break  # End login loop.
            if setup_or_login():  # Valid login only.
                crm = CRM()  # Load saved records after authentication.
                if crm.menu():  # If main menu returns True, exit chosen.
                    print("Goodbye!")  # Exit confirmation.
                    break  # End application.
                print("Logged out")  # False means logout; return to login loop.
    except (OSError, ValueError, TypeError, KeyError, DuplicateCustomerError) as error:  # Startup storage/data errors stop safely.
        print("Cannot continue:", error)  # Report blocker; no further changes.
    except (KeyboardInterrupt, EOFError):  # Ctrl+C or end of input.
        print("\nApplication closed")  # Friendly stop message.


if __name__ == "__main__":  # Direct execution only.
    run()  # Start application.
