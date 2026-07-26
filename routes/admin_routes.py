"""
Findora - Admin Routes
Full platform oversight: manage users, approve/reject businesses,
manage categories, and view analytics.
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.user import User
from models.business import Business
from models.category import Category
from utils.decorators import role_required

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@role_required("admin")
def dashboard():
    stats = {
        "total_users": User.count_all(),
        "total_businesses": Business.count_all(),
        "pending_businesses": Business.count_by_status("pending"),
        "approved_businesses": Business.count_by_status("approved"),
    }
    recent_businesses = Business.search(status=None)[:8]
    return render_template("admin_dashboard.html", stats=stats, recent_businesses=recent_businesses)


@admin_bp.route("/users")
@role_required("admin")
def manage_users():
    users = User.get_all()
    return render_template("admin_users.html", users=users)


@admin_bp.route("/users/<int:user_id>/toggle", methods=["POST"])
@role_required("admin")
def toggle_user(user_id):
    user = User.find_by_id(user_id)
    if user:
        User.set_active(user_id, 0 if user["is_active"] else 1)
        flash("User status updated.", "success")
    return redirect(url_for("admin.manage_users"))


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@role_required("admin")
def delete_user(user_id):
    User.delete(user_id)
    flash("User deleted.", "info")
    return redirect(url_for("admin.manage_users"))


@admin_bp.route("/businesses")
@role_required("admin")
def manage_businesses():
    status_filter = request.args.get("status")
    businesses = Business.search(status=status_filter) if status_filter else Business.search(status=None)
    return render_template("admin_businesses.html", businesses=businesses, status_filter=status_filter)


@admin_bp.route("/businesses/<int:business_id>/approve", methods=["POST"])
@role_required("admin")
def approve_business(business_id):
    Business.set_status(business_id, "approved")
    flash("Business approved.", "success")
    return redirect(url_for("admin.manage_businesses"))


@admin_bp.route("/businesses/<int:business_id>/reject", methods=["POST"])
@role_required("admin")
def reject_business(business_id):
    Business.set_status(business_id, "rejected")
    flash("Business rejected.", "info")
    return redirect(url_for("admin.manage_businesses"))


@admin_bp.route("/businesses/<int:business_id>/feature", methods=["POST"])
@role_required("admin")
def feature_business(business_id):
    business = Business.find_by_id(business_id)
    Business.set_featured(business_id, 0 if business["is_featured"] else 1)
    flash("Featured status updated.", "success")
    return redirect(url_for("admin.manage_businesses"))


@admin_bp.route("/businesses/<int:business_id>/delete", methods=["POST"])
@role_required("admin")
def delete_business(business_id):
    Business.delete(business_id)
    flash("Business listing deleted.", "info")
    return redirect(url_for("admin.manage_businesses"))


@admin_bp.route("/categories", methods=["GET", "POST"])
@role_required("admin")
def manage_categories():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        icon = request.form.get("icon", "fa-store").strip()
        description = request.form.get("description", "").strip()
        if name:
            Category.create(name, icon, description)
            flash("Category added.", "success")
        return redirect(url_for("admin.manage_categories"))

    categories = Category.with_business_count()
    return render_template("admin_categories.html", categories=categories)


@admin_bp.route("/categories/<int:category_id>/delete", methods=["POST"])
@role_required("admin")
def delete_category(category_id):
    Category.delete(category_id)
    flash("Category deleted.", "info")
    return redirect(url_for("admin.manage_categories"))
