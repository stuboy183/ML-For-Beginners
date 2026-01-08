#!/usr/bin/env python3
"""
Espacio Studios Instagram Automation
Main automation script for posting to Instagram from Google Sheets/Drive
"""

import os
import sys
import time
import logging
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
import schedule

from google_sheets_manager import GoogleSheetsManager
from google_drive_manager import GoogleDriveManager
from instagram_poster import InstagramPoster


# Set up logging
def setup_logging(log_level: str = "INFO"):
    """Configure logging for the application"""
    log_dir = Path(__file__).parent / "logs"
    log_dir.mkdir(exist_ok=True)

    log_file = log_dir / f"instagram_automation_{datetime.now().strftime('%Y%m%d')}.log"

    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout)
        ]
    )


logger = logging.getLogger(__name__)


class InstagramAutomation:
    """Main automation class that orchestrates the posting workflow"""

    def __init__(self):
        """Initialize the automation with configuration from environment variables"""
        # Load environment variables
        load_dotenv()

        # Get configuration
        self.instagram_account_id = os.getenv('INSTAGRAM_BUSINESS_ACCOUNT_ID')
        self.facebook_access_token = os.getenv('FACEBOOK_PAGE_ACCESS_TOKEN')
        self.google_credentials_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH')
        self.sheet_id = os.getenv('GOOGLE_SHEET_ID')
        self.drive_folder_id = os.getenv('GOOGLE_DRIVE_FOLDER_ID')
        self.sheet_name = os.getenv('SHEET_NAME', 'Posts')
        self.auto_post_enabled = os.getenv('AUTO_POST_ENABLED', 'true').lower() == 'true'
        self.check_interval = int(os.getenv('CHECK_INTERVAL_MINUTES', '60'))

        # Validate required configuration
        self._validate_config()

        # Initialize managers
        self.sheets_manager = GoogleSheetsManager(
            self.google_credentials_path,
            self.sheet_id,
            self.sheet_name
        )

        self.drive_manager = GoogleDriveManager(
            self.google_credentials_path,
            self.drive_folder_id
        )

        self.instagram_poster = InstagramPoster(
            self.instagram_account_id,
            self.facebook_access_token
        )

        # Create temp directory for downloaded images
        self.temp_dir = Path(__file__).parent / "temp"
        self.temp_dir.mkdir(exist_ok=True)

        logger.info("Instagram Automation initialized successfully")

    def _validate_config(self):
        """Validate that required configuration is present"""
        required_vars = {
            'INSTAGRAM_BUSINESS_ACCOUNT_ID': self.instagram_account_id,
            'FACEBOOK_PAGE_ACCESS_TOKEN': self.facebook_access_token,
            'GOOGLE_SHEETS_CREDENTIALS_PATH': self.google_credentials_path,
            'GOOGLE_SHEET_ID': self.sheet_id,
        }

        missing_vars = [var for var, value in required_vars.items() if not value]

        if missing_vars:
            error_msg = f"Missing required environment variables: {', '.join(missing_vars)}"
            logger.error(error_msg)
            raise ValueError(error_msg)

    def process_pending_posts(self):
        """Main workflow: Check for pending posts and publish them"""
        try:
            logger.info("Checking for posts ready to publish...")

            # Get posts ready to publish
            ready_posts = self.sheets_manager.get_posts_ready_to_publish()

            if not ready_posts:
                logger.info("No posts ready to publish at this time")
                return

            logger.info(f"Processing {len(ready_posts)} posts")

            for post in ready_posts:
                self._process_single_post(post)

        except Exception as e:
            logger.error(f"Error in process_pending_posts: {e}", exc_info=True)

    def _process_single_post(self, post: dict):
        """
        Process and publish a single post

        Args:
            post: Dictionary containing post data from Google Sheets
        """
        image_name = post.get('image_name', '')
        caption = post.get('caption', '')

        if not image_name:
            logger.warning("Post missing image_name, skipping")
            return

        logger.info(f"Processing post: {image_name}")

        try:
            # Step 1: Download image from Google Drive
            temp_image_path = self.temp_dir / image_name
            success = self.drive_manager.download_file_by_name(image_name, str(temp_image_path))

            if not success:
                error_msg = f"Failed to download image: {image_name}"
                logger.error(error_msg)
                self._update_post_failed(image_name, error_msg)
                return

            # Step 2: Validate image
            if not self.instagram_poster.validate_image(str(temp_image_path)):
                error_msg = "Image validation failed"
                logger.error(error_msg)
                self._update_post_failed(image_name, error_msg)
                self._cleanup_temp_file(temp_image_path)
                return

            # Step 3: Upload image to a publicly accessible location
            # Note: Instagram requires a publicly accessible URL
            # For this demo, we'll need to upload to a hosting service
            # Here's a placeholder - in production, upload to your hosting service
            logger.warning("Image downloaded but needs to be hosted publicly for Instagram API")
            logger.warning("Please implement image hosting (e.g., AWS S3, Cloudinary, etc.)")

            # Placeholder URL - replace with actual hosted URL
            # image_url = self.upload_to_hosting_service(temp_image_path)
            image_url = None

            if not image_url:
                error_msg = "Image hosting not implemented. Please upload image manually or configure hosting service."
                logger.error(error_msg)
                self._update_post_failed(image_name, error_msg)
                self._cleanup_temp_file(temp_image_path)
                return

            # Step 4: Post to Instagram
            media_id = self.instagram_poster.post_image(image_url, caption)

            if media_id:
                # Success!
                logger.info(f"Successfully posted to Instagram. Media ID: {media_id}")
                self._update_post_success(image_name)
            else:
                error_msg = "Failed to post to Instagram"
                logger.error(error_msg)
                self._update_post_failed(image_name, error_msg)

            # Clean up temp file
            self._cleanup_temp_file(temp_image_path)

        except Exception as e:
            error_msg = f"Error processing post: {str(e)}"
            logger.error(error_msg, exc_info=True)
            self._update_post_failed(image_name, error_msg)

    def _update_post_success(self, image_name: str):
        """Update Google Sheet to mark post as successfully posted"""
        row_number = self.sheets_manager.find_row_number(image_name)
        if row_number:
            posted_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.sheets_manager.update_post_status(row_number, 'posted', posted_date)

    def _update_post_failed(self, image_name: str, error_message: str):
        """Update Google Sheet to mark post as failed with error message"""
        row_number = self.sheets_manager.find_row_number(image_name)
        if row_number:
            self.sheets_manager.update_post_status(row_number, 'failed')
            self.sheets_manager.add_error_log(row_number, error_message)

    def _cleanup_temp_file(self, file_path: Path):
        """Remove temporary file"""
        try:
            if file_path.exists():
                file_path.unlink()
                logger.debug(f"Cleaned up temp file: {file_path}")
        except Exception as e:
            logger.warning(f"Failed to cleanup temp file: {e}")

    def run_once(self):
        """Run the automation once"""
        logger.info("Running Instagram automation (single run)")
        self.process_pending_posts()
        logger.info("Automation run completed")

    def run_scheduled(self):
        """Run the automation on a schedule"""
        logger.info(f"Starting scheduled automation (checking every {self.check_interval} minutes)")

        # Schedule the job
        schedule.every(self.check_interval).minutes.do(self.process_pending_posts)

        # Run immediately on start
        self.process_pending_posts()

        # Keep running
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute

    def test_connection(self):
        """Test connections to all services"""
        logger.info("Testing connections...")

        try:
            # Test Instagram
            account_info = self.instagram_poster.get_account_info()
            if account_info:
                logger.info(f"✓ Instagram connected: @{account_info.get('username')}")
            else:
                logger.error("✗ Instagram connection failed")

            # Test Google Sheets
            pending = self.sheets_manager.get_pending_posts()
            logger.info(f"✓ Google Sheets connected: {len(pending)} pending posts")

            # Test Google Drive
            files = self.drive_manager.list_files_in_folder(5)
            logger.info(f"✓ Google Drive connected: {len(files)} files in folder")

            logger.info("Connection tests completed")

        except Exception as e:
            logger.error(f"Connection test failed: {e}", exc_info=True)


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(description='Espacio Studios Instagram Automation')
    parser.add_argument(
        '--mode',
        choices=['test', 'once', 'scheduled'],
        default='scheduled',
        help='Run mode: test connections, run once, or run on schedule'
    )
    parser.add_argument(
        '--log-level',
        default='INFO',
        choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
        help='Logging level'
    )

    args = parser.parse_args()

    # Setup logging
    setup_logging(args.log_level)

    try:
        # Initialize automation
        automation = InstagramAutomation()

        # Run based on mode
        if args.mode == 'test':
            automation.test_connection()
        elif args.mode == 'once':
            automation.run_once()
        else:  # scheduled
            automation.run_scheduled()

    except KeyboardInterrupt:
        logger.info("Automation stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
