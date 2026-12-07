from datetime import date  # Follow-up date validate cheyyadaniki.


def required(value, field):  # Empty input ni validate chese reusable function.
    value = value.strip()  # Extra spaces remove chestham.
    if not value:  # Empty string ayithe.
        raise ValueError(f"{field} is required")  # Invalid input reject chestham.
    return value  # Cleaned string return chestham.


def validate_contact(name, email, phone):  # Customer name, email, phone verify chestham.
    name = required(name, "Name")  # Name mandatory.
    email = required(email, "Email").lower()  # Email lowercase lo store chestham.
    phone = required(phone, "Phone")  # Phone string ga teesukuntam.
    parts = email.split("@")  # Email @ daggara split chestham.
    if len(parts) != 2 or not parts[0] or "." not in parts[1] or any(c.isspace() for c in email):  # Basic email format check.
        raise ValueError("Enter a valid email")  # Invalid email reject chestham.
    if len(phone) != 10 or not phone.isascii() or not phone.isdigit():  # Demo rule: 10 digits.
        raise ValueError("Phone must contain 10 digits")  # Phone valid kaakapothe error.
    return name, email, phone  # Clean contact details tuple return chestham.


def choice_value(value, options):  # Allowed options nunchi matching value find chestham.
    for option in options:  # Prathi valid option iterate chestham.
        if value.strip().lower() == option.lower():  # Case insensitive matching.
            return option  # Standardized option return.
    raise ValueError("Choose one of: " + ", ".join(options))  # Invalid choice ki message.


def valid_date(value):  # YYYY-MM-DD date validation.
    parsed = date.fromisoformat(value.strip())  # Input string ni date object ga parse.
    if parsed < date.today():  # Past follow-up date allow cheyyamu.
        raise ValueError("Follow-up date cannot be in the past")  # Past date reject.
    return parsed.isoformat()  # Date ni JSON-friendly string ga return.
