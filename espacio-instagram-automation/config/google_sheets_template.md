# Google Sheets Template for Instagram Automation

Create a Google Sheet with the following columns:

## Required Columns

| Column Name      | Description                                           | Example                        |
|------------------|-------------------------------------------------------|--------------------------------|
| image_name       | Name of the image file in Google Drive               | `espacio_studio_001.jpg`       |
| caption          | Caption text for the Instagram post                  | `Beautiful workspace! #design` |
| status           | Current status of the post                           | `pending`, `posted`, `failed`  |
| scheduled_date   | When to post (YYYY-MM-DD HH:MM format)               | `2026-01-15 14:30`            |
| posted_date      | When the post was published (auto-filled)            | `2026-01-15 14:32:15`         |
| error_log        | Error messages if posting failed (auto-filled)       | `[2026-01-15] Image not found` |

## Example Data

```
image_name              | caption                                    | status   | scheduled_date    | posted_date | error_log
------------------------|--------------------------------------------|----------|-------------------|-------------|----------
studio_photo_001.jpg    | Our beautiful new workspace! #design       | pending  | 2026-01-10 15:00  |             |
team_meeting.jpg        | Team collaboration at its finest 🎨        | posted   | 2026-01-09 12:00  | 2026-01-09 12:01:23 |
office_tour.jpg         | Check out our creative space! #architecture| scheduled| 2026-01-12 10:00  |             |
```

## Status Values

- **pending**: Ready to be posted (will post immediately if no scheduled_date)
- **scheduled**: Will post when scheduled_date is reached
- **posted**: Successfully posted to Instagram
- **failed**: Failed to post (check error_log for details)

## Tips

1. Leave `scheduled_date` empty to post immediately
2. Use 24-hour time format for scheduled_date
3. Make sure image names match exactly with files in Google Drive
4. The automation will automatically update `posted_date` when successful
5. Check `error_log` column if status shows `failed`
