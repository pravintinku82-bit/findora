"""
Findora - User Model
Handles all database operations related to the `users` table:
registration, authentication, profile updates, and role management.
"""

from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db


class User:

    @staticmethod
    def create(full_name, email, password, role="user", phone=None):
        """Creates a new user record with a securely hashed password."""
        db = get_db()
        password_hash = generate_password_hash(password)
        with db.cursor() as cur:
            cur.execute(
                """INSERT INTO users (full_name, email, password_hash, phone, role)
                   VALUES (%s, %s, %s, %s, %s)""",
                (full_name, email, password_hash, phone, role),
            )
            user_id = cur.lastrowid

            # If registering as a business owner, create the linked profile row
            if role == "owner":
                cur.execute(
                    "INSERT INTO business_owners (user_id, company_name) VALUES (%s, %s)",
                    (user_id, full_name),
                )
        return user_id

    @staticmethod
    def find_by_email(email):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT * FROM users WHERE email = %s", (email,))
            return cur.fetchone()

    @staticmethod
    def find_by_id(user_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
            return cur.fetchone()

    @staticmethod
    def verify_password(stored_hash, password):
        return check_password_hash(stored_hash, password)

    @staticmethod
    def update_profile(user_id, full_name, phone, profile_image=None):
        db = get_db()
        with db.cursor() as cur:
            if profile_image:
                cur.execute(
                    """UPDATE users SET full_name=%s, phone=%s, profile_image=%s
                       WHERE id=%s""",
                    (full_name, phone, profile_image, user_id),
                )
            else:
                cur.execute(
                    "UPDATE users SET full_name=%s, phone=%s WHERE id=%s",
                    (full_name, phone, user_id),
                )

    @staticmethod
    def get_all(role=None):
        db = get_db()
        with db.cursor() as cur:
            if role:
                cur.execute("SELECT * FROM users WHERE role=%s ORDER BY created_at DESC", (role,))
            else:
                cur.execute("SELECT * FROM users ORDER BY created_at DESC")
            return cur.fetchall()

    @staticmethod
    def set_active(user_id, is_active):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("UPDATE users SET is_active=%s WHERE id=%s", (is_active, user_id))

    @staticmethod
    def delete(user_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("DELETE FROM users WHERE id=%s", (user_id,))

    @staticmethod
    def count_all():
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total FROM users")
            return cur.fetchone()["total"]
