import requests
import os
from urllib.parse import urlparse
import hashlib

def fetch_image(url):
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Set User-Agent to avoid 403 Forbidden errors
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes

        # Check Content-Type to ensure it's an image
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} is not an image (Content-Type: {content_type})")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate default filename if empty
        if not filename:
            filename = "downloaded_image.jpg"

        # Check for duplicates using hash of content
        img_hash = hashlib.md5(response.content).hexdigest()
        filepath = os.path.join("Fetched_Images", filename)

        # If duplicate exists, rename file
        if os.path.exists(filepath):
            filename = f"{img_hash[:8]}_{filename}"
            filepath = os.path.join("Fetched_Images", filename)

        # Save image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs
    urls = input("Please enter image URLs (comma separated): ").split(",")

    for url in urls:
        url = url.strip()
        if url:
            fetch_image(url)

    print("\nConnection strengthened. Community enriched.")


if __name__ == "__main__":
    main()
