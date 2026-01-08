"""
Instagram Poster for Espacio Studios
Handles posting images and captions to Instagram using the Instagram Graph API
"""

import os
import time
import logging
import requests
from typing import Optional, Dict
from PIL import Image

logger = logging.getLogger(__name__)


class InstagramPoster:
    """Posts content to Instagram using the Instagram Graph API"""

    GRAPH_API_VERSION = "v18.0"
    BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}"

    def __init__(self, business_account_id: str, access_token: str):
        """
        Initialize the Instagram Poster

        Args:
            business_account_id: Instagram Business Account ID
            access_token: Long-lived Facebook Page Access Token
        """
        self.business_account_id = business_account_id
        self.access_token = access_token

    def validate_image(self, image_path: str) -> bool:
        """
        Validate image meets Instagram requirements

        Args:
            image_path: Path to the image file

        Returns:
            True if valid, False otherwise
        """
        try:
            with Image.open(image_path) as img:
                width, height = img.size

                # Check aspect ratio (must be between 4:5 and 1.91:1)
                aspect_ratio = width / height

                if aspect_ratio < 0.8:  # 4:5 = 0.8
                    logger.error(f"Image aspect ratio too tall: {aspect_ratio}")
                    return False

                if aspect_ratio > 1.91:
                    logger.error(f"Image aspect ratio too wide: {aspect_ratio}")
                    return False

                # Check minimum resolution (should be at least 320px on shortest side)
                if min(width, height) < 320:
                    logger.error(f"Image resolution too low: {width}x{height}")
                    return False

                # Check file size (Instagram recommends < 8MB)
                file_size = os.path.getsize(image_path)
                if file_size > 8 * 1024 * 1024:  # 8MB in bytes
                    logger.warning(f"Image file size is large: {file_size / 1024 / 1024:.2f}MB")

                logger.info(f"Image validation passed: {width}x{height}, ratio: {aspect_ratio:.2f}")
                return True

        except Exception as e:
            logger.error(f"Error validating image: {e}")
            return False

    def upload_image_to_instagram(self, image_url: str, caption: str) -> Optional[str]:
        """
        Upload image to Instagram and create a media container

        Args:
            image_url: Publicly accessible URL of the image
            caption: Caption text for the post

        Returns:
            Creation ID if successful, None otherwise
        """
        try:
            url = f"{self.BASE_URL}/{self.business_account_id}/media"

            payload = {
                'image_url': image_url,
                'caption': caption,
                'access_token': self.access_token
            }

            response = requests.post(url, data=payload)
            response.raise_for_status()

            result = response.json()
            creation_id = result.get('id')

            logger.info(f"Image uploaded successfully. Creation ID: {creation_id}")
            return creation_id

        except requests.exceptions.RequestException as e:
            logger.error(f"Error uploading image to Instagram: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response: {e.response.text}")
            return None

    def publish_media(self, creation_id: str) -> Optional[str]:
        """
        Publish a media container to Instagram

        Args:
            creation_id: Media container ID from upload_image_to_instagram

        Returns:
            Instagram media ID if successful, None otherwise
        """
        try:
            url = f"{self.BASE_URL}/{self.business_account_id}/media_publish"

            payload = {
                'creation_id': creation_id,
                'access_token': self.access_token
            }

            response = requests.post(url, data=payload)
            response.raise_for_status()

            result = response.json()
            media_id = result.get('id')

            logger.info(f"Media published successfully. Media ID: {media_id}")
            return media_id

        except requests.exceptions.RequestException as e:
            logger.error(f"Error publishing media: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response: {e.response.text}")
            return None

    def post_image(self, image_url: str, caption: str, wait_time: int = 30) -> Optional[str]:
        """
        Complete workflow to post an image to Instagram

        Args:
            image_url: Publicly accessible URL of the image
            caption: Caption text for the post
            wait_time: Seconds to wait between upload and publish (default: 30)

        Returns:
            Instagram media ID if successful, None otherwise
        """
        try:
            # Step 1: Upload image and create media container
            creation_id = self.upload_image_to_instagram(image_url, caption)
            if not creation_id:
                return None

            # Step 2: Wait for Instagram to process the image
            logger.info(f"Waiting {wait_time} seconds for Instagram to process the image...")
            time.sleep(wait_time)

            # Step 3: Publish the media
            media_id = self.publish_media(creation_id)
            return media_id

        except Exception as e:
            logger.error(f"Error in post_image workflow: {e}")
            return None

    def check_media_status(self, creation_id: str) -> Dict:
        """
        Check the status of a media container

        Args:
            creation_id: Media container ID

        Returns:
            Dictionary with status information
        """
        try:
            url = f"{self.BASE_URL}/{creation_id}"

            params = {
                'fields': 'status_code,status',
                'access_token': self.access_token
            }

            response = requests.get(url, params=params)
            response.raise_for_status()

            result = response.json()
            logger.info(f"Media status: {result}")
            return result

        except requests.exceptions.RequestException as e:
            logger.error(f"Error checking media status: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response: {e.response.text}")
            return {}

    def get_account_info(self) -> Dict:
        """
        Get Instagram Business Account information

        Returns:
            Dictionary with account information
        """
        try:
            url = f"{self.BASE_URL}/{self.business_account_id}"

            params = {
                'fields': 'id,username,name,profile_picture_url,followers_count,media_count',
                'access_token': self.access_token
            }

            response = requests.get(url, params=params)
            response.raise_for_status()

            result = response.json()
            logger.info(f"Account info retrieved: {result.get('username')}")
            return result

        except requests.exceptions.RequestException as e:
            logger.error(f"Error getting account info: {e}")
            if hasattr(e, 'response') and e.response is not None:
                logger.error(f"Response: {e.response.text}")
            return {}
