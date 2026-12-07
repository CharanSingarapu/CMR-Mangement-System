from datetime import datetime  # Interaction timestamp kosam.


class Interaction:  # Call, email, meeting, feedback record class.
    def __init__(self, interaction_id, customer_id, kind, description, timestamp=None):  # Interaction attributes initialize.
        self.interaction_id = interaction_id  # Unique interaction ID.
        self.customer_id = customer_id  # Related customer ID.
        self.kind = kind  # Communication type.
        self.description = description  # Communication details.
        self.timestamp = timestamp or datetime.now().isoformat(timespec="seconds")  # Saved timestamp or current date-time.


    def __str__(self):  # Readable interaction display.
        return f"{self.interaction_id} | {self.customer_id} | {self.kind} | {self.timestamp} | {self.description}"  # Fields combine chestham.


    def to_dict(self):  # JSON-friendly representation.
        return dict(self.__dict__)  # Object attributes dictionary copy.
