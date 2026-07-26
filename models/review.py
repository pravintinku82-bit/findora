"""
Findora - Review Model
Handles ratings and reviews left by users on businesses.
"""

from database.db import get_db


class Review:

    @staticmethod
    def create(business_id, user_id, rating, comment):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """INSERT INTO reviews (business_id, user_id, rating, comment)
                   VALUES (%s, %s, %s, %s)""",
                (business_id, user_id, rating, comment),
            )
            return cur.lastrowid

    @staticmethod
    def find_by_business(business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT r.*, u.full_name, u.profile_image
                   FROM reviews r JOIN users u ON r.user_id = u.id
                   WHERE r.business_id = %s
                   ORDER BY r.created_at DESC""",
                (business_id,),
            )
            return cur.fetchall()

    @staticmethod
    def user_already_reviewed(business_id, user_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "SELECT id FROM reviews WHERE business_id=%s AND user_id=%s",
                (business_id, user_id),
            )
            return cur.fetchone() is not None

    @staticmethod
    def delete(review_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("DELETE FROM reviews WHERE id=%s", (review_id,))

    @staticmethod
    def average_rating(business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "SELECT COALESCE(AVG(rating),0) AS avg_rating, COUNT(*) AS total FROM reviews WHERE business_id=%s",
                (business_id,),
            )
            return cur.fetchone()
