class FollowUp:  # Scheduled customer follow-up class.
    def __init__(self, followup_id, customer_id, due_date, description, status="Pending"):  # Object create and restore fields.
        self.followup_id = followup_id  # Follow-up unique ID.
        self.customer_id = customer_id  # Customer relationship.
        self.due_date = due_date  # Scheduled date (YYYY-MM-DD).
        self.description = description  # Follow-up task details.
        self.status = status  # Default Pending; later Completed.


    def complete(self):  # Follow-up complete cheyyadaniki method.
        self.status = "Completed"  # Status update chestham.


    def __str__(self):  # print() ki readable representation.
        return f"{self.followup_id} | {self.customer_id} | {self.due_date} | {self.status} | {self.description}"  # Follow-up fields show.


    def to_dict(self):  # Object serialize cheyyadaniki.
        return dict(self.__dict__)  # Attribute dictionary copy return.
