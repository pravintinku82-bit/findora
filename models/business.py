"""
Findora - Business Model
Handles all database operations for the `businesses` table, including
search/filter logic, approval workflow, and aggregated rating stats.
"""

from database.db import get_db


class Business:

    @staticmethod
    def create(owner_id, category_id, name, description, address, city,
               latitude, longitude, phone, email, website, opening_hours, cover_image):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """INSERT INTO businesses
                   (owner_id, category_id, name, description, address, city,
                    latitude, longitude, phone, email, website, opening_hours, cover_image)
                   VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
                (owner_id, category_id, name, description, address, city,
                 latitude, longitude, phone, email, website, opening_hours, cover_image),
            )
            return cur.lastrowid

    @staticmethod
    def update(business_id, category_id, name, description, address, city,
               phone, email, website, opening_hours, cover_image=None):
        db = get_db()
        with db.cursor() as cur:
            if cover_image:
                cur.execute(
                    """UPDATE businesses SET category_id=%s, name=%s, description=%s,
                       address=%s, city=%s, phone=%s, email=%s, website=%s,
                       opening_hours=%s, cover_image=%s WHERE id=%s""",
                    (category_id, name, description, address, city, phone,
                     email, website, opening_hours, cover_image, business_id),
                )
            else:
                cur.execute(
                    """UPDATE businesses SET category_id=%s, name=%s, description=%s,
                       address=%s, city=%s, phone=%s, email=%s, website=%s,
                       opening_hours=%s WHERE id=%s""",
                    (category_id, name, description, address, city, phone,
                     email, website, opening_hours, business_id),
                )

    @staticmethod
    def delete(business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("DELETE FROM businesses WHERE id=%s", (business_id,))

    @staticmethod
    def find_by_id(business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT b.*, c.name AS category_name, c.icon AS category_icon,
                          u.full_name AS owner_name
                   FROM businesses b
                   JOIN categories c ON b.category_id = c.id
                   JOIN users u ON b.owner_id = u.id
                   WHERE b.id = %s""",
                (business_id,),
            )
            return cur.fetchone()

    @staticmethod
    def find_by_owner(owner_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT b.*, c.name AS category_name
                   FROM businesses b JOIN categories c ON b.category_id = c.id
                   WHERE b.owner_id=%s ORDER BY b.created_at DESC""",
                (owner_id,),
            )
            return cur.fetchall()

    @staticmethod
    def search(keyword=None, category_id=None, city=None, status="approved"):
        db = get_db()
        query = """SELECT b.*, c.name AS category_name, c.icon AS category_icon,
                          COALESCE(AVG(r.rating), 0) AS avg_rating,
                          COUNT(DISTINCT r.id) AS review_count
                   FROM businesses b
                   JOIN categories c ON b.category_id = c.id
                   LEFT JOIN reviews r ON r.business_id = b.id
                   WHERE 1=1"""
        params = []

        if status:
            query += " AND b.status = %s"
            params.append(status)
        if keyword:
            query += " AND (b.name LIKE %s OR b.description LIKE %s)"
            params += [f"%{keyword}%", f"%{keyword}%"]
        if category_id:
            query += " AND b.category_id = %s"
            params.append(category_id)
        if city:
            query += " AND b.city LIKE %s"
            params.append(f"%{city}%")

        query += " GROUP BY b.id ORDER BY b.created_at DESC"

        with db.cursor() as cur:
            cur.execute(query, params)
            return cur.fetchall()

    @staticmethod
    def featured(limit=6):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT b.*, c.name AS category_name, c.icon AS category_icon,
                          COALESCE(AVG(r.rating), 0) AS avg_rating,
                          COUNT(DISTINCT r.id) AS review_count
                   FROM businesses b
                   JOIN categories c ON b.category_id = c.id
                   LEFT JOIN reviews r ON r.business_id = b.id
                   WHERE b.status='approved' AND b.is_featured = 1
                   GROUP BY b.id
                   ORDER BY b.created_at DESC LIMIT %s""",
                (limit,),
            )
            return cur.fetchall()

    @staticmethod
    def popular(limit=6):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                """SELECT b.*, c.name AS category_name, c.icon AS category_icon,
                          COALESCE(AVG(r.rating), 0) AS avg_rating,
                          COUNT(DISTINCT r.id) AS review_count
                   FROM businesses b
                   JOIN categories c ON b.category_id = c.id
                   LEFT JOIN reviews r ON r.business_id = b.id
                   WHERE b.status='approved'
                   GROUP BY b.id
                   ORDER BY avg_rating DESC, review_count DESC LIMIT %s""",
                (limit,),
            )
            return cur.fetchall()

    @staticmethod
    def set_status(business_id, status):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("UPDATE businesses SET status=%s WHERE id=%s", (status, business_id))

    @staticmethod
    def set_featured(business_id, is_featured):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("UPDATE businesses SET is_featured=%s WHERE id=%s", (is_featured, business_id))

    @staticmethod
    def count_all():
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total FROM businesses")
            return cur.fetchone()["total"]

    @staticmethod
    def count_by_status(status):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS total FROM businesses WHERE status=%s", (status,))
            return cur.fetchone()["total"]

    @staticmethod
    def add_image(business_id, image_path):
        db = get_db()
        with db.cursor() as cur:
            cur.execute(
                "INSERT INTO business_images (business_id, image_path) VALUES (%s, %s)",
                (business_id, image_path),
            )

    @staticmethod
    def get_images(business_id):
        db = get_db()
        with db.cursor() as cur:
            cur.execute("SELECT * FROM business_images WHERE business_id=%s", (business_id,))
            return cur.fetchall()
