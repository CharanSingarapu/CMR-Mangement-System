class ReportManager:  # Summary and category-wise reports.
    def __init__(self, customers, interactions, followups, complaints):  # Manager instances receive.
        self.customers = customers  # Customer manager.
        self.interactions = interactions  # Interaction manager.
        self.followups = followups  # Follow-up manager.
        self.complaints = complaints  # Complaint manager.


    def summary(self):  # Customer category counts display.
        print("Total customers:", len(self.customers))  # Magic method __len__ count.
        for category in ("Regular", "Premium", "VIP"):  # Category loop.
            count = sum(c.category == category for c in self.customers.customers.values())  # True counts as 1; category-wise count.
            print(category + " customers:", count)  # Display category count.


    def complaint_summary(self):  # Complaint status and priority counts.
        for status in ("Pending", "In Progress", "Resolved"):  # Status loop.
            print(status + ":", len(self.complaints.by_status(status)))  # Count complaints per status.
        for priority in ("Low", "Medium", "High"):  # Priority loop.
            print(priority + " priority:", sum(r.priority == priority for r in self.complaints.records))  # Priority-wise count.
