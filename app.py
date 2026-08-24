"""
Findora - Smart Local Business Discovery Platform
Main application entrypoint. Wires together config, database,
blueprints, and template-global helpers.
"""

import cloudinary

from flask import Flask
from config import Config
from database.db import init_app as init_db
from utils.helpers import star_range

# Blueprints
from routes.auth_routes import auth_bp
from routes.main_routes import main_bp
from routes.user_routes import user_bp
from routes.owner_routes import owner_bp
from routes.admin_routes import admin_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Cloudinary Configuration
    cloudinary.config(
        cloud_name=app.config["CLOUDINARY_CLOUD_NAME"],
        api_key=app.config["CLOUDINARY_API_KEY"],
        api_secret=app.config["CLOUDINARY_API_SECRET"],
        secure=True
    )

    # Database
    init_db(app)

    # Blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(owner_bp)
    app.register_blueprint(admin_bp)

    # Make star_range() available inside every Jinja template
    app.jinja_env.globals.update(star_range=star_range)

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )