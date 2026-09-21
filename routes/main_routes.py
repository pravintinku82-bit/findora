"""
Findora - Main Public Routes
Home page, static pages, business search/listing, and business
details -- business details require user login.
"""

from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from models.business import Business
from models.category import Category
from models.review import Review
from models.favorite import Favorite
from models.user import User

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def home():
    categories = Category.with_business_count()
    featured = Business.featured(limit=6)
    popular = Business.popular(limit=6)

    stats = {
        "businesses": Business.count_all(),
        "users": User.count_all(),
        "categories": len(categories),
    }

    return render_template(
        "index.html",
        categories=categories,
        featured=featured,
        popular=popular,
        stats=stats,
    )


@main_bp.route("/about")
def about():
    return render_template("about.html")


@main_bp.route("/contact", methods=["GET", "POST"])
def contact():
    return render_template("contact.html")


@main_bp.route("/search")
def search():
    keyword = request.args.get("q", "").strip()
    category_id = request.args.get("category") or None
    city = request.args.get("city", "").strip()

    results = Business.search(
        keyword=keyword or None,
        category_id=category_id,
        city=city or None
    )

    categories = Category.get_all()

    return render_template(
        "search_results.html",
        results=results,
        categories=categories,
        keyword=keyword,
        selected_category=category_id,
        city=city,
    )


@main_bp.route("/categories")
def categories():
    all_categories = Category.with_business_count()

    return render_template(
        "categories.html",
        categories=all_categories
    )


@main_bp.route("/business/<int:business_id>")
def business_details(business_id):

    # Login required to view full business details
    if "user_id" not in session:
        flash(
            "Please login to view full business details.",
            "warning"
        )
        return redirect(
            url_for("auth.login", next=request.url)
        )

    business = Business.find_by_id(business_id)

    if not business:
        return render_template("404.html"), 404

    images = Business.get_images(business_id)
    reviews = Review.find_by_business(business_id)
    rating_summary = Review.average_rating(business_id)

    is_fav = Favorite.is_favorite(
        session["user_id"],
        business_id
    )

    return render_template(
        "business_details.html",
        business=business,
        images=images,
        reviews=reviews,
        rating_summary=rating_summary,
        is_fav=is_fav,
    )


@main_bp.app_errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404