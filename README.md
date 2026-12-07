# Customer Relationship Management (CRM) System

Educational console-based CRM developed using Advanced Python, OOP, modular packages and JSON file handling. No database or external packages required.

## Run
Extract the project, open its folder in VS Code, and run `py main.py` (Windows) or `python main.py` (Python 3.9+).
On first run select 1 to create a local username and password (12+ characters), then select 1 again to log in. No default password is included.

## Features
- Customer CRUD, contact validation, duplicate detection, categories, searches by ID/name/phone
- Interaction history: calls, emails, meetings and feedback
- Schedule follow-ups; list pending and complete tasks
- Complaint priorities and status tracking
- Customer/category, interaction, follow-up and complaint reports
- JSON persistence, local setup/login/logout
- OOP: inheritance, encapsulation, polymorphism, constructors and magic methods
- Custom exceptions, list comprehensions, lambda sorting, date/time and OS utilities

## Data and limitations
Use fictional data only. All records are local plaintext JSON and ignored by Git. Passwords are salted PBKDF2 hashes, not plaintext; this is a learning login, not a production security system. JSON files are recreated when missing; each file is saved with an atomic replacement, but there is no cross-file transaction or multi-user locking.
Deleting a customer, after confirmation, also deletes their associated records. The menu adds option 9 for logout; option 8 exits. Phone numbers use 10 digits and emails use a basic format check.
