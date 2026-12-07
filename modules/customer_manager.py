from uuid import uuid4  # Unique ID generation.
from models.customer import customer_from_dict  # Customer reconstruction helper.
from utilities.exceptions import CustomerNotFoundError, DuplicateCustomerError  # Custom exception imports.
from utilities.validators import validate_contact, choice_value  # Input validators.


CATEGORIES = ("Regular", "Premium", "VIP")  # Supported customer categories.


class CustomerManager:  # Customer CRUD and search operations.
    def __init__(self, customers):  # Existing customers ni accept chestham.
        self.customers = {c.customer_id: c for c in customers}  # ID key and object value dictionary.
        if len(self.customers) != len(customers):  # Duplicate saved IDs check.
            raise DuplicateCustomerError("Duplicate customer IDs in saved data")  # Invalid saved data reject.


    def __len__(self):  # len(manager) magic method.
        return len(self.customers)  # Number of registered customers.


    def find(self, customer_id):  # Exact customer ID lookup.
        if customer_id not in self.customers:  # If ID missing.
            raise CustomerNotFoundError("Customer not found")  # Custom error raise.
        return self.customers[customer_id]  # Customer object return.


    def check_duplicate(self, email, phone, exclude=None):  # Duplicate contact validation.
        for customer in self.customers.values():  # Registered customers loop.
            if customer.customer_id != exclude and (customer.email == email or customer.phone == phone):  # Existing email/phone match, current ID ignore.
                raise DuplicateCustomerError("Email or phone already registered")  # Duplicate customer reject.


    def add(self, name, email, phone, category):  # Register new customer.
        name, email, phone = validate_contact(name, email, phone)  # Validate cleaned fields.
        category = choice_value(category, CATEGORIES)  # Category validate.
        self.check_duplicate(email, phone)  # Duplicate contacts check.
        customer_id = "C-" + uuid4().hex[:10].upper()  # Unique customer ID generate.
        while customer_id in self.customers:  # Extremely rare collision check.
            customer_id = "C-" + uuid4().hex[:10].upper()  # Generate another ID if collision.
        customer = customer_from_dict(dict(customer_id=customer_id, name=name, email=email, phone=phone, category=category))  # Correct subclass construct.
        self.customers[customer_id] = customer  # New object dictionary lo insert.
        return customer  # New customer return.


    def update(self, customer_id, name, email, phone, category):  # Customer details and category update.
        self.find(customer_id)  # Customer exists check.
        name, email, phone = validate_contact(name, email, phone)  # New contacts validate.
        category = choice_value(category, CATEGORIES)  # New category validate.
        self.check_duplicate(email, phone, exclude=customer_id)  # Other customers tho duplicate check.
        self.customers[customer_id] = customer_from_dict(dict(customer_id=customer_id, name=name, email=email, phone=phone, category=category))  # Same ID tho correct category class replace.


    def search(self, query):  # ID, name or phone batti search.
        query = query.strip().lower()  # Case-insensitive text clean.
        if not query:  # Empty search not allowed.
            raise ValueError("Enter a search value")  # User ki prompt.
        return [c for c in self.customers.values() if query in c.customer_id.lower() or query in c.name.lower() or query in c.phone]  # Matching customers filter.


    def all(self):  # All customer records.
        return sorted(self.customers.values(), key=lambda c: (c.name.lower(), c.customer_id))  # Lambda tho name then ID sort.


    def delete(self, customer_id):  # Customer remove chese method.
        self.find(customer_id)  # Existing customer verify.
        del self.customers[customer_id]  # Dictionary nunchi customer delete.
