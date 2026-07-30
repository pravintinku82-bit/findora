"""
Findora - Authentication Routes
Handles registration, login, and logout for all roles
(user, business owner). Admin accounts are created separately
via create_admin.py for security.
"""

from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from database.db import get_db
from models.user import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")
        phone = request.form.get("phone", "").strip()
        role = request.form.get("role", "user")

        # --- Validation ---
        if not full_name or not email or not password:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("auth.register"))

        if password != confirm_password:
            flash("Passwords do not match.", "danger")
            return redirect(url_for("auth.register"))

        if len(password) < 6:
            flash("Password must be at least 6 characters long.", "danger")
            return redirect(url_for("auth.register"))

        if role not in ("user", "owner"):
            role = "user"

        if User.find_by_email(email):
            flash("An account with this email already exists.", "danger")
            return redirect(url_for("auth.register"))

        user_id = User.create(
            full_name,
            email,
            password,
            role=role,
            phone=phone
        )

        # Auto login after registration
        session["user_id"] = user_id
        session["full_name"] = full_name
        session["role"] = role

        flash("Account created successfully! Welcome to Findora.", "success")

        return redirect(
            url_for("user.dashboard")
            if role == "user"
            else url_for("owner.dashboard")
        )

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Find user by email
        user = User.find_by_email(email)

        # Production database debugging
        db = get_db()

        with db.cursor() as cur:
            cur.execute("SELECT DATABASE() AS db_name")
            db_info = cur.fetchone()

            cur.execute("SELECT COUNT(*) AS total FROM users")
            user_count = cur.fetchone()

        print("DEBUG DATABASE:", db_info["db_name"])
        print("DEBUG USERS COUNT:", user_count["total"])
        print("DEBUG LOGIN EMAIL:", email)

        # DEBUG 1: User lookup
        if not user:
            flash("DEBUG: USER NOT FOUND", "danger")
            return redirect(url_for("auth.login"))

        # DEBUG 2: Password verification
        if not User.verify_password(user["password_hash"], password):
            flash("DEBUG: PASSWORD FAILED", "danger")
            return redirect(url_for("auth.login"))

        # DEBUG 3: Account status
        if not user["is_active"]:
            flash("DEBUG: USER INACTIVE", "danger")
            return redirect(url_for("auth.login"))

        # Login successful
        session["user_id"] = user["id"]
        session["full_name"] = user["full_name"]
        session["role"] = user["role"]

        flash(f"Welcome back, {user['full_name']}!", "success")

        # Redirect based on role
        if user["role"] == "admin":
            return redirect(url_for("admin.dashboard"))

        elif user["role"] == "owner":
            return redirect(url_for("owner.dashboard"))

        else:
            return redirect(url_for("user.dashboard"))

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.home"))