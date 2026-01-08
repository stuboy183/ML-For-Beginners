"""
Google Drive Manager for Instagram Automation
Handles downloading images from Google Drive
"""

import os
import io
import logging
from typing import Optional
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from google.oauth2.service_account import Credentials

logger = logging.getLogger(__name__)


class GoogleDriveManager:
    """Manages interactions with Google Drive for image retrieval"""

    SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

    def __init__(self, credentials_path: str, folder_id: Optional[str] = None):
        """
        Initialize the Google Drive Manager

        Args:
            credentials_path: Path to Google service account credentials JSON
            folder_id: Optional Google Drive folder ID to search for images
        """
        self.credentials_path = credentials_path
        self.folder_id = folder_id
        self.service = None

        self._authenticate()

    def _authenticate(self):
        """Authenticate with Google Drive API"""
        try:
            credentials = Credentials.from_service_account_file(
                self.credentials_path,
                scopes=self.SCOPES
            )
            self.service = build('drive', 'v3', credentials=credentials)
            logger.info("Successfully authenticated with Google Drive")
        except Exception as e:
            logger.error(f"Failed to authenticate with Google Drive: {e}")
            raise

    def find_file_by_name(self, file_name: str) -> Optional[str]:
        """
        Find a file by name in Google Drive

        Args:
            file_name: Name of the file to find

        Returns:
            File ID if found, None otherwise
        """
        try:
            # Build query
            query = f"name='{file_name}' and trashed=false"
            if self.folder_id:
                query += f" and '{self.folder_id}' in parents"

            # Search for file
            results = self.service.files().list(
                q=query,
                spaces='drive',
                fields='files(id, name, mimeType)',
                pageSize=1
            ).execute()

            files = results.get('files', [])

            if not files:
                logger.warning(f"File not found: {file_name}")
                return None

            file_id = files[0]['id']
            logger.info(f"Found file: {file_name} (ID: {file_id})")
            return file_id

        except Exception as e:
            logger.error(f"Error searching for file: {e}")
            return None

    def download_file(self, file_id: str, destination_path: str) -> bool:
        """
        Download a file from Google Drive

        Args:
            file_id: Google Drive file ID
            destination_path: Local path where file should be saved

        Returns:
            True if successful, False otherwise
        """
        try:
            # Get file metadata
            file_metadata = self.service.files().get(fileId=file_id).execute()
            file_name = file_metadata.get('name', 'unknown')

            # Request file content
            request = self.service.files().get_media(fileId=file_id)

            # Download file
            fh = io.BytesIO()
            downloader = MediaIoBaseDownload(fh, request)

            done = False
            while not done:
                status, done = downloader.next_chunk()
                if status:
                    logger.debug(f"Download progress: {int(status.progress() * 100)}%")

            # Write to file
            fh.seek(0)
            with open(destination_path, 'wb') as f:
                f.write(fh.read())

            logger.info(f"Downloaded file: {file_name} to {destination_path}")
            return True

        except Exception as e:
            logger.error(f"Error downloading file: {e}")
            return False

    def download_file_by_name(self, file_name: str, destination_path: str) -> bool:
        """
        Find and download a file by name

        Args:
            file_name: Name of the file to download
            destination_path: Local path where file should be saved

        Returns:
            True if successful, False otherwise
        """
        file_id = self.find_file_by_name(file_name)
        if not file_id:
            return False

        return self.download_file(file_id, destination_path)

    def list_files_in_folder(self, page_size: int = 10) -> list:
        """
        List files in the configured folder

        Args:
            page_size: Number of files to return (default: 10)

        Returns:
            List of file dictionaries with id, name, and mimeType
        """
        try:
            query = "trashed=false"
            if self.folder_id:
                query = f"'{self.folder_id}' in parents and trashed=false"

            results = self.service.files().list(
                q=query,
                spaces='drive',
                fields='files(id, name, mimeType, createdTime)',
                pageSize=page_size,
                orderBy='createdTime desc'
            ).execute()

            files = results.get('files', [])
            logger.info(f"Found {len(files)} files in folder")

            return files

        except Exception as e:
            logger.error(f"Error listing files: {e}")
            return []
