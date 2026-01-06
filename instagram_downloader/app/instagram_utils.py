# app/instagram_utils.py
import instaloader
import os

def create_download_folder(username):
    download_folder = os.path.join("downloads", username)
    if not os.path.exists(download_folder):
        os.makedirs(download_folder)
    return download_folder

def download_profile(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        download_folder = create_download_folder(username)
        loader.download_profile(username, profile_pic_only=False, target=download_folder)
        return download_folder
    except Exception as e:
        print(f"Error: {e}")
        return None

def download_posts(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        download_folder = create_download_folder(username)
        for post in profile.get_posts():
            loader.download_post(post, target=download_folder)
        return download_folder
    except Exception as e:
        print(f"Error: {e}")
        return None

def download_reels(username):
    loader = instaloader.Instaloader()
    try:
        profile = instaloader.Profile.from_username(loader.context, username)
        download_folder = create_download_folder(username)
        for post in profile.get_posts():
            if post.is_video:
                loader.download_post(post, target=download_folder)
        return download_folder
    except Exception as e:
        print(f"Error: {e}")
        return None
