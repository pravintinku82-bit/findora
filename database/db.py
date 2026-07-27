"""
Findora - Database Connection Helper
Provides a single reusable function to get a PyMySQL connection
using the credentials defined in config.py.
"""

import pymysql
import pymysql.cursors
from flask import current_app, g


def get_db():
    """
    Returns a MySQL connection stored in Flask's application context (g).
    Reused across a single request, closed automatically afterwards.
    """

    if "db" not in g:
        g.db = pymysql.connect(
            host=current_app.config["MYSQL_HOST"],
            user=current_app.config["MYSQL_USER"],
            password=current_app.config["MYSQL_PASSWORD"],
            db=current_app.config["MYSQL_DB"],
            port=int(current_app.config["MYSQL_PORT"]),
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True,

            # Aiven MySQL requires SSL
            ssl={"ssl": {}},
        )

    return g.db


def close_db(e=None):
    """
    Closes the database connection at the end of the request.
    """

    db = g.pop("db", None)

    if db is not None:
        db.close()


def init_app(app):
    """
    Registers the close_db function to run after every request.
    """

    app.teardown_appcontext(close_db)