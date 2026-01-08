#!/usr/bin/env python3
"""
Setup Helper for Espacio Instagram Automation
Helps validate configuration and setup
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def print_header(text):
    """Print a formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)


def check_env_file():
    """Check if .env file exists and has required variables"""
    print_header("Checking Environment Configuration")

    env_path = Path(__file__).parent / ".env"

    if not env_path.exists():
        print("❌ .env file not found")
        print("   → Copy .env.example to .env and fill in your credentials")
        return False

    print("✅ .env file exists")

    # Load and check variables
    load_dotenv()

    required_vars = [
        'INSTAGRAM_BUSINESS_ACCOUNT_ID',
        'FACEBOOK_PAGE_ACCESS_TOKEN',
        'GOOGLE_SHEETS_CREDENTIALS_PATH',
        'GOOGLE_SHEET_ID',
    ]

    missing_vars = []
    for var in required_vars:
        value = os.getenv(var)
        if not value or value.startswith('your_'):
            missing_vars.append(var)
            print(f"❌ {var} is not configured")
        else:
            # Mask sensitive values
            if 'TOKEN' in var or 'ID' in var:
                masked = value[:8] + "..." if len(value) > 8 else "***"
                print(f"✅ {var} = {masked}")
            else:
                print(f"✅ {var} = {value}")

    if missing_vars:
        print(f"\n⚠️  Please configure these variables in .env:")
        for var in missing_vars:
            print(f"   - {var}")
        return False

    return True


def check_credentials_file():
    """Check if Google credentials file exists"""
    print_header("Checking Google Credentials")

    load_dotenv()
    creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH', 'config/google_credentials.json')
    creds_file = Path(__file__).parent / creds_path

    if not creds_file.exists():
        print(f"❌ Google credentials file not found at: {creds_path}")
        print("   → Download service account JSON key from Google Cloud Console")
        print("   → Save it as config/google_credentials.json")
        return False

    print(f"✅ Google credentials file exists: {creds_path}")

    # Try to read it
    try:
        import json
        with open(creds_file, 'r') as f:
            creds = json.load(f)
            email = creds.get('client_email', 'unknown')
            print(f"   Service Account: {email}")
            print("   → Make sure this email has access to your Google Sheet and Drive folder")
        return True
    except Exception as e:
        print(f"❌ Error reading credentials file: {e}")
        return False


def check_dependencies():
    """Check if required Python packages are installed"""
    print_header("Checking Python Dependencies")

    required_packages = [
        'google-auth',
        'google-api-python-client',
        'gspread',
        'requests',
        'python-dotenv',
        'pillow',
        'schedule',
    ]

    missing_packages = []

    for package in required_packages:
        try:
            # Try to import the package
            package_import = package.replace('-', '_').replace('_', '.')
            if package == 'pillow':
                package_import = 'PIL'
            elif package == 'google-api-python-client':
                package_import = 'googleapiclient'

            __import__(package_import.split('.')[0])
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package}")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n⚠️  Install missing packages:")
        print(f"   pip install {' '.join(missing_packages)}")
        return False

    return True


def check_directories():
    """Check if required directories exist"""
    print_header("Checking Directory Structure")

    base_dir = Path(__file__).parent
    required_dirs = ['config', 'logs', 'temp']

    all_exist = True
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if not dir_path.exists():
            print(f"⚠️  {dir_name}/ directory doesn't exist, creating...")
            dir_path.mkdir(exist_ok=True)
            print(f"   ✅ Created {dir_name}/")
        else:
            print(f"✅ {dir_name}/ exists")

    return True


def test_instagram_connection():
    """Test Instagram API connection"""
    print_header("Testing Instagram Connection")

    try:
        load_dotenv()
        from instagram_poster import InstagramPoster

        account_id = os.getenv('INSTAGRAM_BUSINESS_ACCOUNT_ID')
        access_token = os.getenv('FACEBOOK_PAGE_ACCESS_TOKEN')

        if not account_id or account_id.startswith('your_'):
            print("⚠️  Instagram credentials not configured, skipping test")
            return True

        poster = InstagramPoster(account_id, access_token)
        info = poster.get_account_info()

        if info and info.get('username'):
            print(f"✅ Connected to Instagram")
            print(f"   Account: @{info.get('username')}")
            print(f"   Followers: {info.get('followers_count', 'N/A')}")
            print(f"   Posts: {info.get('media_count', 'N/A')}")
            return True
        else:
            print("❌ Failed to get Instagram account info")
            print("   → Check your access token and account ID")
            return False

    except Exception as e:
        print(f"❌ Error testing Instagram: {e}")
        return False


def test_google_sheets():
    """Test Google Sheets connection"""
    print_header("Testing Google Sheets Connection")

    try:
        load_dotenv()
        from google_sheets_manager import GoogleSheetsManager

        creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH')
        sheet_id = os.getenv('GOOGLE_SHEET_ID')
        sheet_name = os.getenv('SHEET_NAME', 'Posts')

        if not sheet_id or sheet_id.startswith('your_'):
            print("⚠️  Google Sheets not configured, skipping test")
            return True

        manager = GoogleSheetsManager(creds_path, sheet_id, sheet_name)
        posts = manager.get_pending_posts()

        print(f"✅ Connected to Google Sheets")
        print(f"   Worksheet: {sheet_name}")
        print(f"   Pending posts: {len(posts)}")
        return True

    except Exception as e:
        print(f"❌ Error testing Google Sheets: {e}")
        return False


def test_google_drive():
    """Test Google Drive connection"""
    print_header("Testing Google Drive Connection")

    try:
        load_dotenv()
        from google_drive_manager import GoogleDriveManager

        creds_path = os.getenv('GOOGLE_SHEETS_CREDENTIALS_PATH')
        folder_id = os.getenv('GOOGLE_DRIVE_FOLDER_ID')

        manager = GoogleDriveManager(creds_path, folder_id)
        files = manager.list_files_in_folder(5)

        print(f"✅ Connected to Google Drive")
        if folder_id:
            print(f"   Folder ID: {folder_id}")
        print(f"   Files found: {len(files)}")

        if files:
            print("\n   Recent files:")
            for file in files[:3]:
                print(f"   - {file.get('name')}")

        return True

    except Exception as e:
        print(f"❌ Error testing Google Drive: {e}")
        return False


def main():
    """Run all setup checks"""
    print("\n" + "🚀 " * 20)
    print("  Espacio Studios Instagram Automation - Setup Helper")
    print("🚀 " * 20)

    checks = [
        ("Dependencies", check_dependencies),
        ("Directories", check_directories),
        ("Environment File", check_env_file),
        ("Google Credentials", check_credentials_file),
    ]

    # Run basic checks
    all_passed = True
    for name, check_func in checks:
        if not check_func():
            all_passed = False

    if not all_passed:
        print("\n" + "=" * 60)
        print("❌ Setup incomplete. Please fix the issues above.")
        print("=" * 60)
        return 1

    # Run connection tests
    print("\n" + "=" * 60)
    print("  Running Connection Tests")
    print("=" * 60)

    connection_checks = [
        ("Instagram", test_instagram_connection),
        ("Google Sheets", test_google_sheets),
        ("Google Drive", test_google_drive),
    ]

    for name, check_func in connection_checks:
        try:
            check_func()
        except Exception as e:
            print(f"❌ {name} test failed: {e}")

    print("\n" + "=" * 60)
    print("✅ Setup verification complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Add images to your Google Drive folder")
    print("2. Add post data to your Google Sheet")
    print("3. Run: python main.py --mode test")
    print("4. Run: python main.py --mode once")
    print("5. Run: python main.py --mode scheduled")
    print("\n")

    return 0


if __name__ == '__main__':
    sys.exit(main())
