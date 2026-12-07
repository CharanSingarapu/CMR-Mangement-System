import getpass  # Password input screen lo display kakunda read.
import hashlib  # Password hashing.
import hmac  # Constant-time hash comparison.
import secrets  # Random salt generation.
from utilities.file_handler import load_json, save_json  # Local authentication record storage.


def password_hash(password, salt):  # Password ni salted hash ga convert chestham.
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 600000).hex()  # PBKDF2 hash; plaintext password store cheyyamu.


def setup_or_login():  # First run setup or existing account login.
    record = load_json("auth.json", default={})  # Authentication record load.
    if record == {}:  # First run empty record.
        print("First run: create your local CRM login")  # Setup prompt.
        username = input("Choose username: ").strip()  # Username enter.
        password = getpass.getpass("Choose password (12+ characters): ")  # Hidden password input.
        if not username or len(password) < 12:  # Basic credential validation.
            print("Username and at least 12 password characters required")  # Invalid setup message.
            return False  # Setup not completed.
        if password != getpass.getpass("Confirm password: "):  # Password confirmation match check.
            print("Passwords do not match")  # Mismatch message.
            return False  # Setup fail.
        salt = secrets.token_hex(16)  # Unique random salt.
        save_json("auth.json", dict(username=username, salt=salt, password_hash=password_hash(password, salt)))  # Only hash and salt save.
        print("Local login created. Please sign in.")  # Setup complete message.
        return False  # Login prompt next loop.
    if not isinstance(record, dict) or not all(key in record for key in ("username", "salt", "password_hash")):  # Invalid auth file check.
        raise ValueError("Invalid authentication file")  # Corrupt login data stop.
    for attempt in range(3):  # Up to three login attempts.
        username = input("Username: ").strip()  # Username entry.
        password = getpass.getpass("Password: ")  # Hidden password entry.
        if username == record["username"] and hmac.compare_digest(password_hash(password, record["salt"]), record["password_hash"]):  # Username and password hash match.
            print("Login successful!")  # Success message.
            return True  # Main menu access.
        print("Invalid username or password")  # Failed attempt.
    print("Too many failed attempts")  # Three failures notification.
    return False  # Back to login screen.
