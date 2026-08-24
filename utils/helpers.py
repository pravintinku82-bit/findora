"""
Findora - General Helper Functions
Small reusable utilities: file validation, secure filenames, etc.
"""

import cloudinary.uploader

from flask import current_app


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in current_app.config["ALLOWED_EXTENSIONS"]
    )


def save_uploaded_file(file_storage, subfolder=""):
    """
    Uploads an image to Cloudinary and returns the permanent
    secure URL to store in the database.
    """

    if not file_storage or file_storage.filename == "":
        return None

    if not allowed_file(file_storage.filename):
        return None

    try:
        result = cloudinary.uploader.upload(
            file_storage,
            folder=f"findora/{subfolder}" if subfolder else "findora"
        )

        return result.get("secure_url")

    except Exception as e:
        print(f"Cloudinary upload error: {e}")
        return None


def star_range():
    """Used in templates to render 5-star rating widgets."""
    return range(1, 6)