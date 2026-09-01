"""
Findora - Business Owner Routes
Allows business owners to list, add, edit, and delete their
own businesses, and view basic performance stats.
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.business import Business
from models.category import Category
from models.review import Review
from utils.decorators import role_required
from utils.helpers import save_uploaded_file

owner_bp = Blueprint("owner", __name__, url_prefix="/owner")


@owner_bp.route("/dashboard")
@role_required("owner")
def dashboard():
    businesses = Business.find_by_owner(session["user_id"])
    return render_template("owner_dashboard.html", businesses=businesses)


@owner_bp.route("/business/add", methods=["GET", "POST"])
@role_required("owner")
def add_business():
    categories = Category.get_all()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        category_id = request.form.get("category_id")
        description = request.form.get("description", "").strip()
        address = request.form.get("address", "").strip()
        city = request.form.get("city", "").strip()
        latitude = request.form.get("latitude") or None
        longitude = request.form.get("longitude") or None
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()
        website = request.form.get("website", "").strip()
        opening_hours = request.form.get("opening_hours", "").strip()

        # Cover image upload
        cover_file = request.files.get("cover_image")
        cover_path = save_uploaded_file(
            cover_file,
            subfolder="businesses"
        )

        # DEBUG - image upload check
        print("========================================")
        print("DEBUG FILE:", cover_file)
        print(
            "DEBUG FILENAME:",
            cover_file.filename if cover_file else None
        )
        print("DEBUG COVER PATH:", cover_path)
        print("========================================")

        if not name or not category_id:
            flash(
                "Business name and category are required.",
                "danger"
            )
            return redirect(url_for("owner.add_business"))

        business_id = Business.create(
            session["user_id"],
            category_id,
            name,
            description,
            address,
            city,
            latitude,
            longitude,
            phone,
            email,
            website,
            opening_hours,
            cover_path
        )

        flash(
            "Business submitted successfully! "
            "It will appear once approved by admin.",
            "success"
        )

        return redirect(url_for("owner.dashboard"))

    return render_template(
        "add_business.html",
        categories=categories
    )


@owner_bp.route(
    "/business/edit/<int:business_id>",
    methods=["GET", "POST"]
)
@role_required("owner")
def edit_business(business_id):

    business = Business.find_by_id(business_id)
    categories = Category.get_all()

    if not business or business["owner_id"] != session["user_id"]:
        flash(
            "You are not authorized to edit this business.",
            "danger"
        )
        return redirect(url_for("owner.dashboard"))

    if request.method == "POST":

        category_id = request.form.get("category_id")
        name = request.form.get("name", "").strip()
        description = request.form.get("description", "").strip()
        address = request.form.get("address", "").strip()
        city = request.form.get("city", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()
        website = request.form.get("website", "").strip()
        opening_hours = request.form.get(
            "opening_hours",
            ""
        ).strip()

        # Cover image upload
        cover_file = request.files.get("cover_image")

        cover_path = (
            save_uploaded_file(
                cover_file,
                subfolder="businesses"
            )
            if cover_file
            else None
        )

        # DEBUG - image upload check
        print("========================================")
        print("EDIT BUSINESS ID:", business_id)
        print("DEBUG FILE:", cover_file)
        print(
            "DEBUG FILENAME:",
            cover_file.filename if cover_file else None
        )
        print("DEBUG COVER PATH:", cover_path)
        print("========================================")

        Business.update(
            business_id,
            category_id,
            name,
            description,
            address,
            city,
            phone,
            email,
            website,
            opening_hours,
            cover_path
        )

        flash(
            "Business updated successfully.",
            "success"
        )

        return redirect(url_for("owner.dashboard"))

    return render_template(
        "edit_business.html",
        business=business,
        categories=categories
    )


@owner_bp.route(
    "/business/delete/<int:business_id>",
    methods=["POST"]
)
@role_required("owner")
def delete_business(business_id):

    business = Business.find_by_id(business_id)

    if not business or business["owner_id"] != session["user_id"]:
        flash(
            "You are not authorized to delete this business.",
            "danger"
        )
        return redirect(url_for("owner.dashboard"))

    Business.delete(business_id)

    flash("Business deleted.", "info")

    return redirect(url_for("owner.dashboard"))


@owner_bp.route("/business/<int:business_id>/reviews")
@role_required("owner")
def business_reviews(business_id):

    business = Business.find_by_id(business_id)

    if not business or business["owner_id"] != session["user_id"]:
        flash(
            "You are not authorized to view this page.",
            "danger"
        )
        return redirect(url_for("owner.dashboard"))

    reviews = Review.find_by_business(business_id)

    return render_template(
        "owner_reviews.html",
        business=business,
        reviews=reviews
    )