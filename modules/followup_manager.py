from uuid import uuid4  # ID generation.
from models.followup import FollowUp  # FollowUp model import.
from utilities.validators import required, valid_date  # Date and text validation.


class FollowUpManager:  # Follow-up scheduling and completion.
    def __init__(self, records, customers):  # Existing records and customer lookup.
        self.records = records  # List store.
        self.customers = customers  # CustomerManager link.


    def schedule(self, customer_id, due_date, description):  # New follow-up schedule.
        self.customers.find(customer_id)  # Customer exists check.
        due_date = valid_date(due_date)  # Valid future/today date.
        description = required(description, "Description")  # Follow-up description check.
        record = FollowUp("F-" + uuid4().hex[:10].upper(), customer_id, due_date, description)  # New object create.
        self.records.append(record)  # Append to records list.
        return record  # New follow-up return.


    def pending(self):  # Pending tasks list.
        return sorted([r for r in self.records if r.status == "Pending"], key=lambda r: r.due_date)  # Pending only, date order.


    def complete(self, followup_id):  # Complete selected follow-up.
        for record in self.records:  # Search ID in list.
            if record.followup_id == followup_id:  # Matching record check.
                record.complete()  # Model method status update.
                return  # Method stop.
        raise ValueError("Follow-up ID not found")  # No matching ID error.
