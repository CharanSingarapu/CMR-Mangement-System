from datetime import datetime  # Complaint creation date-time.


class Complaint:  # Customer complaint record class.
    def __init__(self, complaint_id, customer_id, description, priority, status="Pending", timestamp=None):  # Complaint details initialize.
        self.complaint_id = complaint_id  # Unique complaint ID.
        self.customer_id = customer_id  # Related customer ID.
        self.description = description  # Complaint explanation.
        self.priority = priority  # Low, Medium or High.
        self.status = status  # Pending/In Progress/Resolved.
        self.timestamp = timestamp or datetime.now().isoformat(timespec="seconds")  # Creation timestamp.


    def __str__(self):  # Complaint display format.
        return f"{self.complaint_id} | {self.customer_id} | {self.priority} | {self.status} | {self.description} | {self.timestamp}"  # Record details return.


    def to_dict(self):  # JSON serialization.
        return dict(self.__dict__)  # Dictionary copy.
