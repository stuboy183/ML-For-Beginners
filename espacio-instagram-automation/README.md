# Espacio Studios Instagram Automation

Automated Instagram posting system that reads content from Google Sheets and images from Google Drive, then posts to your Instagram Business account.

## Features

- 📊 **Google Sheets Integration** - Manage your post queue in a simple spreadsheet
- 🖼️ **Google Drive Storage** - Store your images in Google Drive
- 📅 **Scheduled Posting** - Schedule posts for specific dates and times
- 🤖 **Automated Workflow** - Runs continuously or on-demand
- 📝 **Status Tracking** - Automatically updates post status in Google Sheets
- 🔍 **Error Logging** - Detailed error messages for failed posts
- ✅ **Image Validation** - Ensures images meet Instagram requirements

## Prerequisites

1. **Instagram Business Account** connected to a Facebook Page
2. **Facebook Developer Account** with an app created
3. **Google Cloud Project** with Sheets and Drive APIs enabled
4. **Python 3.8+** installed

## Setup Instructions

### 1. Instagram & Facebook Setup

#### Create a Facebook App
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app (Business type)
3. Add **Instagram Graph API** product

#### Get Instagram Business Account ID
1. Go to Graph API Explorer
2. Select your app
3. Generate a User Access Token with permissions:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_read_engagement`
4. Make a request to: `me/accounts`
5. Copy your Page's `access_token` and `id`
6. Make a request to: `{page-id}?fields=instagram_business_account`
7. Copy the `instagram_business_account.id`

#### Get Long-Lived Access Token
1. Use the [Access Token Debugger](https://developers.facebook.com/tools/debug/accesstoken/)
2. Exchange your short-lived token for a long-lived token (valid for 60 days)
3. For a permanent solution, set up [token refresh automation](https://developers.facebook.com/docs/facebook-login/guides/access-tokens/get-long-lived)

### 2. Google Cloud Setup

#### Create a Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable these APIs:
   - Google Sheets API
   - Google Drive API

#### Create Service Account
1. Navigate to **IAM & Admin** > **Service Accounts**
2. Click **Create Service Account**
3. Name it (e.g., "instagram-automation")
4. Grant role: **Editor** (or more restricted: Sheets/Drive viewer)
5. Click **Done**
6. Click on the service account
7. Go to **Keys** tab
8. Click **Add Key** > **Create New Key**
9. Choose **JSON** format
10. Download the key file
11. Save it as `config/google_credentials.json`

### 3. Google Sheets Setup

#### Create Your Google Sheet
1. Create a new Google Sheet
2. Name it (e.g., "Espacio Instagram Posts")
3. Create columns according to [template](config/google_sheets_template.md):
   - `image_name`
   - `caption`
   - `status`
   - `scheduled_date`
   - `posted_date`
   - `error_log`

#### Share with Service Account
1. Open your Google Sheet
2. Click **Share**
3. Add your service account email (found in the JSON credentials file)
4. Give it **Editor** access

#### Get Sheet ID
- The Sheet ID is in the URL: `https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit`

### 4. Google Drive Setup

#### Create Images Folder
1. Create a folder in Google Drive for your images
2. Share it with your service account email (Editor access)
3. Get the folder ID from URL: `https://drive.google.com/drive/folders/{FOLDER_ID}`

#### Upload Images
- Upload your images to this folder
- Image names must match exactly with `image_name` column in your sheet

### 5. Installation

```bash
# Navigate to the automation directory
cd espacio-instagram-automation

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 6. Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your credentials
nano .env
```

Fill in your credentials:
```env
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_instagram_business_account_id
FACEBOOK_PAGE_ACCESS_TOKEN=your_long_lived_page_access_token
GOOGLE_SHEETS_CREDENTIALS_PATH=config/google_credentials.json
GOOGLE_SHEET_ID=your_google_sheet_id
GOOGLE_DRIVE_FOLDER_ID=your_google_drive_folder_id
```

## Usage

### Test Connections

```bash
python main.py --mode test
```

This will verify:
- Instagram API connection
- Google Sheets access
- Google Drive access

### Run Once

Process all pending posts immediately:

```bash
python main.py --mode once
```

### Run Scheduled (Recommended)

Run continuously and check for new posts every hour:

```bash
python main.py --mode scheduled
```

Customize check interval in `.env`:
```env
CHECK_INTERVAL_MINUTES=60
```

### Run in Background

Using `screen` (Linux/Mac):
```bash
screen -S instagram-automation
python main.py --mode scheduled
# Press Ctrl+A then D to detach
# Reattach with: screen -r instagram-automation
```

Using `nohup`:
```bash
nohup python main.py --mode scheduled > automation.log 2>&1 &
```

## How to Post

### Immediate Posting

1. Upload image to Google Drive folder
2. Add row to Google Sheet:
   - `image_name`: `my_image.jpg`
   - `caption`: `Your caption here #hashtags`
   - `status`: `pending`
   - `scheduled_date`: (leave empty)
3. The automation will post it on the next check

### Scheduled Posting

1. Upload image to Google Drive folder
2. Add row to Google Sheet:
   - `image_name`: `my_image.jpg`
   - `caption`: `Your caption here #hashtags`
   - `status`: `scheduled`
   - `scheduled_date`: `2026-01-15 14:30`
3. The automation will post it when the scheduled time arrives

## Image Requirements

Instagram has specific image requirements:
- **Aspect Ratio**: Between 4:5 (vertical) and 1.91:1 (horizontal)
- **Minimum Resolution**: 320px on the shortest side
- **Recommended**: 1080px width
- **File Size**: Under 8MB recommended
- **Formats**: JPG, PNG

## Important Notes

### Image Hosting Requirement

⚠️ **Important**: Instagram's Graph API requires images to be accessible via a public URL. The current implementation downloads images from Google Drive but needs an additional step to host them publicly.

**Options:**
1. **AWS S3** - Upload to S3 bucket with public read access
2. **Cloudinary** - Image hosting and CDN service
3. **Imgur** - Free image hosting
4. **Your own web server** - Host images on your domain

You'll need to implement the `upload_to_hosting_service()` function in `main.py` to upload images to your chosen hosting service.

### Example: Using Cloudinary

```python
# Install: pip install cloudinary
import cloudinary
import cloudinary.uploader

def upload_to_hosting_service(self, image_path):
    result = cloudinary.uploader.upload(image_path)
    return result['secure_url']
```

## Troubleshooting

### "Failed to authenticate with Google Sheets"
- Verify `google_credentials.json` is in the correct location
- Ensure the service account email has access to your sheet

### "Image not found in Google Drive"
- Check that image name in sheet matches exactly (case-sensitive)
- Verify service account has access to the Drive folder

### "Failed to post to Instagram"
- Verify your access token is still valid (they expire every 60 days)
- Check that your Instagram account is a Business account
- Ensure image meets Instagram requirements
- Review logs in `logs/` directory for detailed errors

### Access Token Expired
Facebook access tokens expire. You need to:
1. Generate a new long-lived token
2. Update `FACEBOOK_PAGE_ACCESS_TOKEN` in `.env`
3. Restart the automation

## Logs

Logs are stored in `logs/instagram_automation_YYYYMMDD.log`

View logs:
```bash
tail -f logs/instagram_automation_$(date +%Y%m%d).log
```

## Security Best Practices

1. **Never commit** `.env` file or `google_credentials.json`
2. **Restrict** service account permissions to minimum required
3. **Rotate** access tokens regularly
4. **Monitor** logs for unusual activity
5. **Use** environment-specific credentials (dev vs prod)

## Project Structure

```
espacio-instagram-automation/
├── main.py                      # Main automation script
├── google_sheets_manager.py     # Google Sheets integration
├── google_drive_manager.py      # Google Drive integration
├── instagram_poster.py          # Instagram posting logic
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
├── .env                         # Your credentials (not in git)
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
├── config/
│   ├── google_credentials.json  # Google service account key (not in git)
│   └── google_sheets_template.md # Sheet structure reference
├── logs/                        # Application logs (not in git)
└── temp/                        # Temporary image downloads (not in git)
```

## Contributing

This automation was built for Espacio Studios. Feel free to customize it for your needs.

## License

MIT License - Feel free to use and modify

## Support

For issues or questions:
1. Check the logs in `logs/` directory
2. Review this README
3. Check Instagram Graph API documentation
4. Verify your credentials and permissions

## Roadmap

Potential enhancements:
- [ ] Implement automatic image hosting integration
- [ ] Support for video posts
- [ ] Support for carousel posts (multiple images)
- [ ] Instagram Stories support
- [ ] Analytics and insights tracking
- [ ] Automatic hashtag generation
- [ ] Image editing and filters
- [ ] Automatic token refresh
- [ ] Web dashboard for management
- [ ] Email notifications for failed posts
