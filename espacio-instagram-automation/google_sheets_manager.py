"""
Google Sheets Manager for Instagram Automation
Handles reading and updating post data from Google Sheets
"""

import os
import logging
from datetime import datetime
from typing import List, Dict, Optional
import gspread
from google.oauth2.service_account import Credentials

logger = logging.getLogger(__name__)


class GoogleSheetsManager:
    """Manages interactions with Google Sheets for post scheduling and tracking"""

    SCOPES = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive.readonly'
    ]

    def __init__(self, credentials_path: str, sheet_id: str, sheet_name: str = "Posts"):
        """
        Initialize the Google Sheets Manager

        Args:
            credentials_path: Path to Google service account credentials JSON
            sheet_id: Google Sheet ID (from the URL)
            sheet_name: Name of the worksheet/tab (default: "Posts")
        """
        self.credentials_path = credentials_path
        self.sheet_id = sheet_id
        self.sheet_name = sheet_name
        self.client = None
        self.spreadsheet = None
        self.worksheet = None

        self._authenticate()

    def _authenticate(self):
        """Authenticate with Google Sheets API"""
        try:
            credentials = Credentials.from_service_account_file(
                self.credentials_path,
                scopes=self.SCOPES
            )
            self.client = gspread.authorize(credentials)
            self.spreadsheet = self.client.open_by_key(self.sheet_id)
            self.worksheet = self.spreadsheet.worksheet(self.sheet_name)
            logger.info(f"Successfully authenticated with Google Sheets: {self.sheet_name}")
        except Exception as e:
            logger.error(f"Failed to authenticate with Google Sheets: {e}")
            raise

    def get_pending_posts(self) -> List[Dict[str, any]]:
        """
        Get all posts with status 'pending' or 'scheduled'

        Returns:
            List of dictionaries containing post data
        """
        try:
            # Get all records as dictionaries
            all_records = self.worksheet.get_all_records()

            # Filter for pending posts
            pending_posts = [
                record for record in all_records
                if record.get('status', '').lower() in ['pending', 'scheduled']
            ]

            logger.info(f"Found {len(pending_posts)} pending posts")
            return pending_posts

        except Exception as e:
            logger.error(f"Error fetching pending posts: {e}")
            return []

    def get_posts_ready_to_publish(self) -> List[Dict[str, any]]:
        """
        Get posts that are ready to be published now
        Checks scheduled_date against current time

        Returns:
            List of dictionaries containing post data ready to publish
        """
        try:
            pending_posts = self.get_pending_posts()
            current_time = datetime.now()

            ready_posts = []
            for post in pending_posts:
                scheduled_date = post.get('scheduled_date', '')

                # If no scheduled date, it's ready to post
                if not scheduled_date or scheduled_date.strip() == '':
                    ready_posts.append(post)
                    continue

                # Parse scheduled date and check if it's time to post
                try:
                    scheduled_time = datetime.strptime(scheduled_date, '%Y-%m-%d %H:%M')
                    if scheduled_time <= current_time:
                        ready_posts.append(post)
                except ValueError:
                    logger.warning(f"Invalid date format for post: {scheduled_date}")
                    # If date is invalid, skip this post
                    continue

            logger.info(f"Found {len(ready_posts)} posts ready to publish")
            return ready_posts

        except Exception as e:
            logger.error(f"Error getting posts ready to publish: {e}")
            return []

    def update_post_status(self, row_number: int, status: str, posted_date: Optional[str] = None):
        """
        Update the status of a post in the sheet

        Args:
            row_number: Row number in the sheet (1-indexed, including header)
            status: New status (e.g., 'posted', 'failed', 'pending')
            posted_date: Optional datetime when post was published
        """
        try:
            # Find column indices
            headers = self.worksheet.row_values(1)
            status_col = headers.index('status') + 1

            # Update status
            self.worksheet.update_cell(row_number, status_col, status)
            logger.info(f"Updated row {row_number} status to: {status}")

            # Update posted_date if provided
            if posted_date and 'posted_date' in headers:
                posted_col = headers.index('posted_date') + 1
                self.worksheet.update_cell(row_number, posted_col, posted_date)
                logger.info(f"Updated row {row_number} posted_date to: {posted_date}")

        except Exception as e:
            logger.error(f"Error updating post status: {e}")

    def find_row_number(self, image_name: str) -> Optional[int]:
        """
        Find the row number for a post with the given image name

        Args:
            image_name: Name of the image file

        Returns:
            Row number (1-indexed) or None if not found
        """
        try:
            # Get all values from image_name column
            headers = self.worksheet.row_values(1)
            image_col = headers.index('image_name') + 1
            image_names = self.worksheet.col_values(image_col)

            # Find the row (add 1 because list is 0-indexed but sheets are 1-indexed)
            if image_name in image_names:
                return image_names.index(image_name) + 1

            return None

        except Exception as e:
            logger.error(f"Error finding row number: {e}")
            return None

    def add_error_log(self, row_number: int, error_message: str):
        """
        Add error message to the error_log column if it exists

        Args:
            row_number: Row number in the sheet
            error_message: Error message to log
        """
        try:
            headers = self.worksheet.row_values(1)
            if 'error_log' in headers:
                error_col = headers.index('error_log') + 1
                timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                log_entry = f"[{timestamp}] {error_message}"
                self.worksheet.update_cell(row_number, error_col, log_entry)
        except Exception as e:
            logger.error(f"Error adding error log: {e}")
