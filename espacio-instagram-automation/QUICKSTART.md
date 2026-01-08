# Quick Start Guide - Espacio Studios Instagram Automation

Get up and running in 15 minutes!

## Prerequisites Checklist

- [ ] Instagram Business Account
- [ ] Facebook Page connected to Instagram
- [ ] Facebook Developer Account
- [ ] Google Cloud Account
- [ ] Python 3.8+ installed

## Setup Steps

### 1. Clone & Install (2 minutes)

```bash
cd espacio-instagram-automation
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Get Instagram Credentials (5 minutes)

1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create an app → Business type
3. Add Instagram Graph API product
4. Go to Graph API Explorer:
   - Get User Access Token with: `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`
   - Call: `me/accounts` → Copy your page's `access_token` and `id`
   - Call: `{page-id}?fields=instagram_business_account` → Copy the account ID
5. Exchange for long-lived token at [Access Token Tool](https://developers.facebook.com/tools/accesstoken/)

### 3. Setup Google Cloud (5 minutes)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create project or select existing
3. Enable APIs:
   - Google Sheets API
   - Google Drive API
4. Create Service Account:
   - IAM & Admin → Service Accounts → Create
   - Download JSON key
   - Save as `config/google_credentials.json`

### 4. Create Google Sheet (2 minutes)

1. Create new Google Sheet
2. Add columns: `image_name`, `caption`, `status`, `scheduled_date`, `posted_date`, `error_log`
3. Or import: `config/sample_posts.csv`
4. Share with service account email (from credentials JSON)
5. Copy Sheet ID from URL

### 5. Setup Google Drive (1 minute)

1. Create folder in Google Drive
2. Share with service account email
3. Copy folder ID from URL
4. Upload some test images

### 6. Configure (2 minutes)

```bash
cp .env.example .env
nano .env  # Or use your favorite editor
```

Fill in:
```env
INSTAGRAM_BUSINESS_ACCOUNT_ID=your_id_here
FACEBOOK_PAGE_ACCESS_TOKEN=your_token_here
GOOGLE_SHEET_ID=your_sheet_id_here
GOOGLE_DRIVE_FOLDER_ID=your_folder_id_here
```

### 7. Test & Run (2 minutes)

```bash
# Verify setup
python setup_helper.py

# Test connections
python main.py --mode test

# Process posts once
python main.py --mode once

# Run continuously (checks every hour)
python main.py --mode scheduled
```

## First Post Test

1. Upload an image to Google Drive (e.g., `test_image.jpg`)
2. Add to Google Sheet:
   - **image_name**: `test_image.jpg`
   - **caption**: `Testing automation! 🚀`
   - **status**: `pending`
3. Run: `python main.py --mode once`
4. Check your Instagram! 🎉

## Common Issues

### "Failed to authenticate"
→ Check that service account email has access to Sheet and Drive

### "Image not found"
→ Verify image name matches exactly (case-sensitive)

### "Token expired"
→ Regenerate long-lived access token (they last 60 days)

### "Image validation failed"
→ Check image is between 4:5 and 1.91:1 aspect ratio

## Important: Image Hosting

⚠️ Instagram requires publicly accessible image URLs. Current implementation downloads from Google Drive but needs hosting.

**Quick solution**: Use [Cloudinary](https://cloudinary.com/) (free tier available)

```python
# Add to requirements.txt
cloudinary

# In main.py, implement:
import cloudinary.uploader

def upload_to_hosting_service(self, image_path):
    result = cloudinary.uploader.upload(image_path)
    return result['secure_url']
```

Configure Cloudinary in `.env`:
```env
CLOUDINARY_CLOUD_NAME=your_cloud_name
CLOUDINARY_API_KEY=your_api_key
CLOUDINARY_API_SECRET=your_api_secret
```

## Next Steps

- [ ] Set up automatic token refresh
- [ ] Configure image hosting (Cloudinary/S3)
- [ ] Schedule regular posts in Google Sheet
- [ ] Run automation in background
- [ ] Monitor logs for errors

## Support

- 📖 Full documentation: `README.md`
- 🔍 Check logs: `logs/instagram_automation_YYYYMMDD.log`
- 🐛 Issues: Review error messages in Google Sheet's `error_log` column

Happy automating! 🎨
