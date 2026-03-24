import os
from dotenv import load_dotenv
from instagram_utils import auto_publish_image
import requests

load_dotenv()

def test_publish():
    print("--- Instagram Integration Test ---")
    
    # Check dependencies
    print(f"Requests version: {requests.__version__}")
    
    access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    if not access_token:
        print("Error: INSTAGRAM_ACCESS_TOKEN not found in .env.")
        return

    # Sample data
    image_url = "https://picsum.photos/400/600"
    caption = "This is a test post from my AI Marketing Content Generator! ✨ #test #aimarketing"
    
    print(f"Using Token: {access_token[:10]}...")
    print(f"Using Image URL: {image_url}")
    
    print("\nAttempting to publish...")
    # This will likely fail with the current token, but it will show the API integration is working.
    result = auto_publish_image(access_token, image_url, caption)
    
    if result:
        print(f"Success! Post ID: {result}")
    else:
        print("Publishing failed (expected if token is for Basic Display API).")

if __name__ == "__main__":
    test_publish()
