# app/routes.py
from flask import Blueprint, render_template, request, send_file
from .instagram_utils import download_profile, download_posts, download_reels
import os

main_bp = Blueprint('main', __name__)

@main_bp.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form.get("username")
        content_type = request.form.get("content_type")

        # Validate input
        if not username or not content_type:
            return render_template("home.html", error="Please enter a valid username and content type.")

        # Download based on content type
        download_path = ""
        if content_type == "profile":
            download_path = download_profile(username)
        elif content_type == "posts":
            download_path = download_posts(username)
        elif content_type == "reels":
            download_path = download_reels(username)

        if download_path:
            return render_template("download_result.html", message="Download completed!", download_path=download_path)
        else:
            return render_template("home.html", error="An error occurred during the download process.")
    
    return render_template("home.html")

@main_bp.route("/download/<path:filename>")
def download(filename):
    return send_file(os.path.join("downloads", filename), as_attachment=True)
