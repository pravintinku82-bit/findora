"""
Findora - User Routes
Dashboard, profile management, favorites, and review submission
for logged-in regular users.
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.user import User
from models.business import Business
from models.review import Review
from models.favorite import Favorite
from utils.decorators import role_required
from utils.helpers import save_uploaded_file

user_bp = Blueprint("user", __name__, url_prefix="/user")


@user_bp.route("/dashboard")
@role_required("user")
def dashboard():
    favorites = Favorite.get_by_user(session["user_id"])
    return render_template("user_dashboard.html", favorites=favorites)


@user_bp.route("/profile", methods=["GET", "POST"])
@role_required("user", "owner", "admin")
def profile():
    user = User.find_by_id(session["user_id"])

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        phone = request.form.get("phone", "").strip()
        image_file = request.files.get("profile_image")

        image_path = save_uploaded_file(image_file, subfolder="profiles") if image_file else None

        User.update_profile(session["user_id"], full_name, phone, image_path)
        session["full_name"] = full_name
        flash("Profile updated successfully.", "success")
        return redirect(url_for("user.profile"))

    return render_template("profile.html", user=user)


@user_bp.route("/favorites")
@role_required("user")
def favorites():
    favs = Favorite.get_by_user(session["user_id"])
    return render_template("favorites.html", favorites=favs)


@user_bp.route("/favorites/toggle/<int:business_id>", methods=["POST"])
@role_required("user")
def toggle_favorite(business_id):
    if Favorite.is_favorite(session["user_id"], business_id):
        Favorite.remove(session["user_id"], business_id)
        flash("Removed from favorites.", "info")
    else:
        Favorite.add(session["user_id"], business_id)
        flash("Added to favorites.", "success")
    return redirect(url_for("main.business_details", business_id=business_id))


@user_bp.route("/business/<int:business_id>/review", methods=["POST"])
@role_required("user")
def add_review(business_id):
    rating = int(request.form.get("rating", 5))
    comment = request.form.get("comment", "").strip()

    if Review.user_already_reviewed(business_id, session["user_id"]):
        flash("You have already reviewed this business.", "warning")
    else:
        Review.create(business_id, session["user_id"], rating, comment)
        flash("Thanks for your review!", "success")

    return redirect(url_for("main.business_details", business_id=business_id))
