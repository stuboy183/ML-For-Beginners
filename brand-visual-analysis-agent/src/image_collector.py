"""
Image Collector Module
Collects images from various social media platforms for brand analysis.
"""

import os
import json
import time
from datetime import datetime
from typing import List, Dict, Optional
from pathlib import Path
import requests
from PIL import Image
from io import BytesIO


class ImageCollector:
    """Collects brand images from social media platforms."""

    def __init__(self, brand_name: str, output_dir: str = "output"):
        """
        Initialize the ImageCollector.

        Args:
            brand_name: Name of the brand to analyze
            output_dir: Directory to save collected images
        """
        self.brand_name = brand_name
        self.output_dir = Path(output_dir) / brand_name.lower().replace(" ", "_")
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.metadata = []

    def collect_from_instagram(self, username: str, limit: int = 50) -> List[Dict]:
        """
        Collect images from Instagram using instaloader.

        Args:
            username: Instagram username to scrape
            limit: Maximum number of posts to collect

        Returns:
            List of image metadata dictionaries
        """
        try:
            import instaloader

            loader = instaloader.Instaloader(
                download_videos=False,
                download_video_thumbnails=False,
                download_geotags=False,
                download_comments=False,
                save_metadata=True,
                compress_json=False
            )

            print(f"Collecting images from Instagram @{username}...")
            profile = instaloader.Profile.from_username(loader.context, username)

            collected = []
            for idx, post in enumerate(profile.get_posts()):
                if idx >= limit:
                    break

                try:
                    # Download image
                    img_url = post.url
                    response = requests.get(img_url)
                    img = Image.open(BytesIO(response.content))

                    # Save image
                    timestamp = post.date_utc.strftime("%Y%m%d_%H%M%S")
                    filename = f"instagram_{timestamp}_{idx}.jpg"
                    filepath = self.output_dir / "instagram" / filename
                    filepath.parent.mkdir(parents=True, exist_ok=True)

                    img.save(filepath)

                    # Collect metadata
                    metadata = {
                        "platform": "instagram",
                        "filename": str(filepath),
                        "url": post.url,
                        "post_url": f"https://www.instagram.com/p/{post.shortcode}/",
                        "timestamp": post.date_utc.isoformat(),
                        "caption": post.caption if post.caption else "",
                        "likes": post.likes,
                        "comments": post.comments,
                        "is_video": post.is_video,
                        "hashtags": list(post.caption_hashtags) if post.caption_hashtags else [],
                        "location": post.location.name if post.location else None,
                    }

                    collected.append(metadata)
                    self.metadata.append(metadata)

                    print(f"Collected {idx + 1}/{limit}: {filename}")
                    time.sleep(1)  # Rate limiting

                except Exception as e:
                    print(f"Error collecting post {idx}: {e}")
                    continue

            return collected

        except ImportError:
            print("instaloader not installed. Install with: pip install instaloader")
            return []
        except Exception as e:
            print(f"Error collecting from Instagram: {e}")
            return []

    def collect_from_url_list(self, urls: List[str], platform: str = "manual") -> List[Dict]:
        """
        Collect images from a list of URLs.

        Args:
            urls: List of image URLs
            platform: Platform name for metadata

        Returns:
            List of image metadata dictionaries
        """
        collected = []

        for idx, url in enumerate(urls):
            try:
                response = requests.get(url, timeout=10)
                img = Image.open(BytesIO(response.content))

                # Save image
                filename = f"{platform}_{idx:04d}.jpg"
                filepath = self.output_dir / platform / filename
                filepath.parent.mkdir(parents=True, exist_ok=True)

                img.save(filepath)

                metadata = {
                    "platform": platform,
                    "filename": str(filepath),
                    "url": url,
                    "timestamp": datetime.now().isoformat(),
                    "index": idx
                }

                collected.append(metadata)
                self.metadata.append(metadata)

                print(f"Collected {idx + 1}/{len(urls)}: {filename}")
                time.sleep(0.5)

            except Exception as e:
                print(f"Error collecting image {idx} from {url}: {e}")
                continue

        return collected

    def collect_from_directory(self, directory: str, platform: str = "local") -> List[Dict]:
        """
        Collect images from a local directory.

        Args:
            directory: Path to directory containing images
            platform: Platform name for metadata

        Returns:
            List of image metadata dictionaries
        """
        collected = []
        image_extensions = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}

        source_dir = Path(directory)
        if not source_dir.exists():
            print(f"Directory not found: {directory}")
            return []

        for idx, img_path in enumerate(source_dir.glob("*")):
            if img_path.suffix.lower() not in image_extensions:
                continue

            try:
                # Copy to output directory
                img = Image.open(img_path)
                filename = f"{platform}_{idx:04d}{img_path.suffix}"
                filepath = self.output_dir / platform / filename
                filepath.parent.mkdir(parents=True, exist_ok=True)

                img.save(filepath)

                metadata = {
                    "platform": platform,
                    "filename": str(filepath),
                    "source_path": str(img_path),
                    "timestamp": datetime.fromtimestamp(img_path.stat().st_mtime).isoformat(),
                    "index": idx
                }

                collected.append(metadata)
                self.metadata.append(metadata)

                print(f"Collected: {img_path.name}")

            except Exception as e:
                print(f"Error processing {img_path}: {e}")
                continue

        return collected

    def save_metadata(self, filename: str = "metadata.json"):
        """Save collected metadata to JSON file."""
        metadata_path = self.output_dir / filename

        with open(metadata_path, 'w') as f:
            json.dump(self.metadata, f, indent=2)

        print(f"Metadata saved to {metadata_path}")

    def get_metadata(self) -> List[Dict]:
        """Get all collected metadata."""
        return self.metadata
