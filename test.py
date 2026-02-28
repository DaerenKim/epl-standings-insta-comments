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

L = instaloader.Instaloader()
L.login(INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)

profile = instaloader.Profile.from_username(L.context, "daekt000")

print(profile.followers)
print(profile.full_name)
print(profile.followees)
print(profile.is_private)
print(profile.is_verified)

