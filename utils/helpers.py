"""
Findora - General Helper Functions
Small reusable utilities: file validation, secure filenames, etc.
"""

import os
import uuid
from flask import current_app


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]
    )


def save_uploaded_file(file_storage, subfolder=""):
    """
    Saves an uploaded file with a unique name inside
    static/uploads/<subfolder>/ and returns the relative path
    to store in the database.
    """
    if not file_storage or file_storage.filename == "":
        return None
    if not allowed_file(file_storage.filename):
        return None

    ext = file_storage.filename.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"

    folder = os.path.join(current_app.config["UPLOAD_FOLDER"], subfolder)
    os.makedirs(folder, exist_ok=True)

    filepath = os.path.join(folder, unique_name)
    file_storage.save(filepath)

    # Path stored relative to /static for use in templates via url_for('static', ...)
    return os.path.join("uploads", subfolder, unique_name).replace("\\", "/")


def star_range():
    """Used in templates to render 5-star rating widgets."""
    return range(1, 6)
