# Automated Webinar Calendar Inviter  
This script automatically reads attendee details from a Google Sheet and creates a Google Calendar event for everyone — including you — with one click.

It is built using:
- Google Calendar API  
- Google Sheets API  
- OAuth Authentication  
- Python 3.8+  

---

## 📌 Features

### ✔ Fetch Attendees from Google Sheets  
Reads the following columns from your sheet:
- **Name**
- **Email**
- **Webinar Date & Time**

### ✔ Multi-format Date Parsing  
Supports various datetime formats, such as:
- `YYYY-MM-DD HH:MM`
- `DD-MM-YYYY HH:MM`
- `DD/MM/YYYY HH:MM`
- With or without seconds  

### ✔ Auto-generated Calendar Event  
The script:
- Creates a **3-hour Google Calendar event**
- Sets your predefined **webinar join link**
- Adds **all attendees as guests**
- Sends invitations automatically
- Hides guest list for privacy

### ✔ Supports Automatic Token Refresh  
Stores the OAuth credentials in `token.json` for seamless future execution.

---

## 🛠 Setup Instructions

### 1️⃣ Enable Google APIs
Enable the following APIs in Google Cloud Console:
- Google Calendar API  
- Google Sheets API  

Download `credentials.json` and place it in the project folder.

---

### 2️⃣ Install Dependencies

```bash
pip install --upgrade google-api-python-client google-auth google-auth-oauthlib google-auth-httplib2


SHEET_ID = "your_google_sheet_id"
YOUR_EMAIL = "your_email@gmail.com"
WEBINAR_LINK = "your_webinar_join_link"

