"""
Findora - Admin Account Creator
Run this once after setting up the database to create the
first admin account. Password is hashed securely with Werkzeug.

Usage:
    python create_admin.py
"""

from app import create_app
from database.db import get_db
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    db = get_db()
    print("=== Findora: Create Admin Account ===")
    full_name = input("Full name: ").strip() or "Findora Admin"
    email = input("Email: ").strip().lower()
    password = input("Password: ").strip()

    if not email or not password:
        print("Email and password are required. Aborting.")
    else:
        password_hash = generate_password_hash(password)
        with db.cursor() as cur:
            cur.execute("SELECT id FROM users WHERE email=%s", (email,))
            if cur.fetchone():
                print("A user with this email already exists.")
            else:
                cur.execute(
                    """INSERT INTO users (full_name, email, password_hash, role)
                       VALUES (%s, %s, %s, 'admin')""",
                    (full_name, email, password_hash),
                )
                user_id = cur.lastrowid
                cur.execute(
                    "INSERT INTO admins (user_id, access_level) VALUES (%s, 'super')",
                    (user_id,),
                )
                print(f"Admin account created successfully for {email}!")
