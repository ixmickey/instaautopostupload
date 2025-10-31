import os
import time
import shutil
from instagrapi import Client
from getpass import getpass

VIDEO_FOLDER = "videos"
UPLOADED_FOLDER = "uploaded"

CAPTION = "enter captions"

def safe_move(src, dest, retries=5):
    """Try moving a file with retries for Windows file locks"""
    for i in range(retries):
        try:
            shutil.move(src, dest)
            print(f"🗂️ Moved to uploaded/: {os.path.basename(src)}")
            return True
        except PermissionError:
            print(f"⚠️ File still in use... retrying move ({i+1}/{retries})")
            time.sleep(3)
    print(f"❌ Could not move: {os.path.basename(src)}")
    return False

def upload_videos(username, password):
    cl = Client()
    cl.login(username, password)

    os.makedirs(VIDEO_FOLDER, exist_ok=True)
    os.makedirs(UPLOADED_FOLDER, exist_ok=True)

    print(f"\n📂 Watching folder: {VIDEO_FOLDER}\n")

    uploaded_files = set()

    while True:
        for filename in os.listdir(VIDEO_FOLDER):
            if filename.endswith((".mp4", ".mov", ".avi")) and filename not in uploaded_files:
                video_path = os.path.join(VIDEO_FOLDER, filename)
                print(f"📤 Uploading {filename}...")
                try:
                    cl.clip_upload(video_path, caption=CAPTION)
                    print(f"✅ Uploaded: {filename}")
                    time.sleep(5)
                    safe_move(video_path, os.path.join(UPLOADED_FOLDER, filename))
                    uploaded_files.add(filename)
                except Exception as e:
                    print(f"❌ Error uploading {filename}: {e}")

        time.sleep(10)  # check every 10 seconds

if __name__ == "__main__":
    print("📸 Instagram Auto Video Uploader")
    username = input("👤 Enter your Instagram username: ")
    password = getpass("🔑 Enter your Instagram password: ")
    upload_videos(username, password)
