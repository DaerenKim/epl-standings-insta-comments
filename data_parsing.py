import instaloader
import os
import dotenv
import random
import time
import itertools
from urllib.parse import urlparse

# Load environment variables
dotenv.load_dotenv()
INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME')
INSTAGRAM_PASSWORD = os.getenv('INSTAGRAM_PASSWORD')

def extract_shortcode(url):
    """
    Extract shortcode from Instagram URL
    Works for /p/, /reel/, /tv/
    """
    path = urlparse(url).path.strip("/")
    return path.split("/")[1]

# Full Instagram post URL
post_url = "https://www.instagram.com/p/DUl58YLAlNG/"
shortcode = extract_shortcode(post_url)

# Lightweight Instaloader setup (reduces detection risk)
L = instaloader.Instaloader(
    download_pictures=False,
    download_videos=False,
    download_video_thumbnails=False,
    save_metadata=False,
    compress_json=False
)

try:
    # Login
    L.login(INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)
    
    # Small delay after login (important)
    time.sleep(3)

    # Get post object
    post = instaloader.Post.from_shortcode(L.context, shortcode)

    # Delay before fetching comments
    time.sleep(2)

    # Fetch only first 50 comments (safer)
    comments_iter = post.get_comments()
    limited_comments = list(itertools.islice(comments_iter, 50))

    if not limited_comments:
        print("No comments found or access blocked.")
    else:
        # Randomly select up to 10 comments
        sample_size = min(10, len(limited_comments))
        random_comments = random.sample(limited_comments, sample_size)

        print(f"\nShowing {sample_size} random comments:\n")
        for comment in random_comments:
            print(f"{comment.owner.username}: {comment.text}")

except Exception as e:
    print("Error occurred:")
    print(e)