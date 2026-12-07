from uuid import uuid4  # Unique IDs.
from models.complaint import Complaint  # Complaint model.
from utilities.validators import required, choice_value  # Input validation.


class ComplaintManager:  # Complaint registration and tracking.
    def __init__(self, records, customers):  # Existing list and customer manager.
        self.records = records  # Complaint list.
        self.customers = customers  # Customer lookup.


    def register(self, customer_id, description, priority):  # Complaint register.
        self.customers.find(customer_id)  # Customer verify.
        description = required(description, "Description")  # Complaint reason required.
        priority = choice_value(priority, ("Low", "Medium", "High"))  # Priority validate.
        record = Complaint("P-" + uuid4().hex[:10].upper(), customer_id, description, priority)  # New complaint object.
        self.records.append(record)  # List append.
        return record  # New record return.


    def update_status(self, complaint_id, status):  # Existing complaint status change.
        status = choice_value(status, ("Pending", "In Progress", "Resolved"))  # Allowed status validate.
        for record in self.records:  # All complaints search.
            if record.complaint_id == complaint_id:  # Matching ID.
                record.status = status  # Change status.
                return  # Stop after update.
        raise ValueError("Complaint ID not found")  # No matching record.


    def by_status(self, status):  # Filter complaints by status.
        return [r for r in self.records if r.status == status]  # Matching records list.
