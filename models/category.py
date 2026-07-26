"""
Findora - Category Model
Handles CRUD for the `categories` table used to classify businesses.
"""

from database.db import get_db


class Category:

    @staticmethod
    def get_all():
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT * FROM categories ORDER BY name ASC")
            return cur.fetchall()

    @staticmethod
    def find_by_id(category_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT * FROM categories WHERE id=%s", (category_id,))
            return cur.fetchone()

    @staticmethod
    def create(name, icon, description):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "INSERT INTO categories (name, icon, description) VALUES (%s, %s, %s)",
                (name, icon, description),
            )
            return cur.lastrowid

    @staticmethod
    def update(category_id, name, icon, description):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "UPDATE categories SET name=%s, icon=%s, description=%s WHERE id=%s",
                (name, icon, description, category_id),
            )

    @staticmethod
    def delete(category_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("DELETE FROM categories WHERE id=%s", (category_id,))

    @staticmethod
    def with_business_count():
        """Returns categories along with how many approved businesses each has."""
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT c.*, COUNT(b.id) AS business_count
                   FROM categories c
                   LEFT JOIN businesses b
                     ON b.category_id = c.id AND b.status = 'approved'
                   GROUP BY c.id
                   ORDER BY c.name ASC"""
            )
            return cur.fetchall()
