from uuid import uuid4  # Unique record ID generation.
from models.interaction import Interaction  # Interaction class import.
from utilities.validators import required, choice_value  # Validate fields.


class InteractionManager:  # Communication history management.
    def __init__(self, records, customers):  # Existing list and CustomerManager receive.
        self.records = records  # Interaction list store.
        self.customers = customers  # Customer existence lookup connection.


    def add(self, customer_id, kind, description):  # New communication record.
        self.customers.find(customer_id)  # Valid customer ID verify.
        kind = choice_value(kind, ("Call", "Email", "Meeting", "Feedback"))  # Allowed interaction types.
        description = required(description, "Description")  # Description compulsory.
        record = Interaction("I-" + uuid4().hex[:10].upper(), customer_id, kind, description)  # New record object.
        self.records.append(record)  # List lo save.
        return record  # Record return.


    def history(self, customer_id):  # Customer-specific interaction history.
        self.customers.find(customer_id)  # Customer existence validate.
        return [r for r in self.records if r.customer_id == customer_id]  # Matching communications filter.
