"""
Findora - Favorite Model
Lets users bookmark businesses they like for quick access later.
"""

from database.db import get_db


class Favorite:

    @staticmethod
    def add(user_id, business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "INSERT IGNORE INTO favorites (user_id, business_id) VALUES (%s, %s)",
                (user_id, business_id),
            )

    @staticmethod
    def remove(user_id, business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "DELETE FROM favorites WHERE user_id=%s AND business_id=%s",
                (user_id, business_id),
            )

    @staticmethod
    def is_favorite(user_id, business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "SELECT id FROM favorites WHERE user_id=%s AND business_id=%s",
                (user_id, business_id),
            )
            return cur.fetchone() is not None

    @staticmethod
    def get_by_user(user_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT b.*, c.name AS category_name, c.icon AS category_icon,
                          COALESCE(AVG(r.rating), 0) AS avg_rating
                   FROM favorites f
                   JOIN businesses b ON f.business_id = b.id
                   JOIN categories c ON b.category_id = c.id
                   LEFT JOIN reviews r ON r.business_id = b.id
                   WHERE f.user_id = %s
                   GROUP BY b.id
                   ORDER BY f.created_at DESC""",
                (user_id,),
            )
            return cur.fetchall()
