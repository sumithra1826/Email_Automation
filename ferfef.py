from __future__ import print_function
import datetime
import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Scopes required
SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/spreadsheets.readonly'
]

# Google Sheet details
SHEET_ID = "1s9aBuHy7JXp_zLZTHu6GxwasCLZNNlH-5VYa236aqeg"  # your sheet ID
RANGE = "Sheet1!A2:C"  # Name | Email | Webinar Time

# Always include your own Gmail so you also get invites
YOUR_EMAIL = "sumithraprajapat18@gmail.com"  

# Your WebinarJam join link (same for everyone)
WEBINAR_LINK = "https://event.webinarjam.com"

# List of supported datetime formats
DATETIME_FORMATS = [
    "%Y-%m-%d %H:%M",
    "%d-%m-%Y %H:%M",
    "%d/%m/%Y %H:%M",
    "%d/%m/%Y %H:%M:%S",
    "%Y-%m-%d %H:%M:%S"
]

def parse_datetime(dt_str):
    for fmt in DATETIME_FORMATS:
        try:
            return datetime.datetime.strptime(dt_str, fmt)
        except ValueError:
            continue
    return None

def main():
    # -------------------------
    # Authenticate and get creds
    # -------------------------
    creds = None
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # Build Google Calendar & Sheets services
    service_calendar = build('calendar', 'v3', credentials=creds)
    service_sheets = build('sheets', 'v4', credentials=creds)

    # -------------------------
    # Read data from Google Sheets
    # -------------------------
    sheet = service_sheets.spreadsheets()
    result = sheet.values().get(
        spreadsheetId=SHEET_ID,
        range=RANGE
    ).execute()
    rows = result.get('values', [])

    if not rows:
        print("No data found in sheet.")
        return

    # -------------------------
    # Collect attendees list
    # -------------------------
    attendees = [{'email': YOUR_EMAIL}]
    for row in rows:
        if len(row) < 3:
            print("Skipping row, not enough data:", row)
            continue
        name, email, time_str = row
        if email:
            attendees.append({'email': email})

    # -------------------------
    # Find first valid time from sheet
    # -------------------------
    first_valid_time = None
    for row in rows:
        if len(row) < 3:
            continue
        _, _, time_str = row
        dt = parse_datetime(time_str)
        if dt:
            first_valid_time = dt
            break

    if not first_valid_time:
        print("No valid datetime found in sheet.")
        return

    start_time = first_valid_time
    end_time = start_time + datetime.timedelta(hours=3)

    # -------------------------
    # Create the calendar event
    # -------------------------
    event = {
        # 👇 Do NOT set 'id' (let Google set it so organizer is correct)
        'summary': 'Meet Your AI Agent Teammates',
        'location': WEBINAR_LINK,
        'description': f"""
You’re confirmed for the <b>3-hour session on Advanced & Specialized AI Agent Teammates!</b>

Get ready to Meet Your Advanced AI Agent Army 🎉:

<b>What’s inside:</b>

- A guided look at free AI agent platforms you can start using right away

- Live demo of <b>7+ advanced plug-and-play AI agents</b>

- A roadmap to monetize AI and unlock your first $100K potential

<b>📌 Session Link:</b> <a href="{WEBINAR_LINK}">Exclusive Joining Link</a>

Join Our Community on Advanced AI Agents
- <a href="Link">WhatsApp</a>
- <a href="Link"

Stay tuned, your AI Agent Army is ready to meet you.
""",
        'start': {
            'dateTime': start_time.isoformat(),
            'timeZone': 'Asia/Kolkata'
        },
        'end': {
            'dateTime': end_time.isoformat(),
            'timeZone': 'Asia/Kolkata'
        },
        'attendees': attendees,
        'guestsCanSeeOtherGuests': False,
        'reminders': {'useDefault': True}
    }

    service_calendar.events().insert(
        calendarId='primary',
        body=event,
        sendUpdates='all'
    ).execute()

    print(f"✅ Webinar invite sent to {len(attendees)-1} attendees")

if __name__ == '__main__':
    main()
