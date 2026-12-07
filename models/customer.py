from utilities.validators import validate_contact  # Contact data validation import.


class Customer:  # Regular customer blueprint; subclasses ki base class.
    category = "Regular"  # Default customer category.


    def __init__(self, customer_id, name, email, phone):  # Customer object create ayinappudu initializer.
        self.customer_id = customer_id  # Unique customer ID store chestham.
        self.update(name, email, phone)  # Validated customer details set chestham.


    def update(self, name, email, phone):  # Customer details update chese method.
        self.name, self.__email, self.__phone = validate_contact(name, email, phone)  # Contact validation; private attributes store chestham.


    @property  # Getter ni attribute laga access cheyyadaniki decorator.
    def email(self):  # Private email getter.
        return self.__email  # Encapsulated email return.


    @property  # Read-only phone property.
    def phone(self):  # Private phone getter.
        return self.__phone  # Phone value return.


    def service_priority(self):  # Polymorphism example: Regular customer service.
        return "Standard"  # Regular priority label.


    def __str__(self):  # print(customer) ki readable format.
        return f"{self.customer_id} | {self.name} | {self.email} | {self.phone} | {self.category} | Service: {self.service_priority()}"  # Values formatted string.


    def __repr__(self):  # Debugging representation.
        return f"{type(self).__name__}({self.customer_id!r})"  # Class name and ID.


    def __eq__(self, other):  # == operator behavior.
        if not isinstance(other, Customer):  # Different type compare chesthe.
            return NotImplemented  # Python default comparison handling.
        return self.customer_id == other.customer_id  # Same customer ID ayithe True.


    def to_dict(self):  # JSON serialization kosam dictionary.
        return dict(customer_id=self.customer_id, name=self.name, email=self.email, phone=self.phone, category=self.category)  # Customer fields return.


class PremiumCustomer(Customer):  # Inheritance: base Customer properties/methods inherit.
    category = "Premium"  # Premium category label.


    def service_priority(self):  # Method overriding.
        return "Priority"  # Premium customer service priority.


class VIPCustomer(Customer):  # Customer class ki another child class.
    category = "VIP"  # VIP category label.


    def service_priority(self):  # Same method different implementation.
        return "Highest"  # VIP service priority.


def customer_from_dict(row):  # JSON dictionary nunchi correct Customer object create.
    classes = {"Regular": Customer, "Premium": PremiumCustomer, "VIP": VIPCustomer}  # Category to class mapping.
    cls = classes[row["category"]]  # Stored category base chesi class select.
    return cls(row["customer_id"], row["name"], row["email"], row["phone"])  # Object reconstruct chestham.
