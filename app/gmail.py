from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email.utils import parseaddr

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
]

BASE_DIR = Path(__file__).resolve().parent.parent
TOKEN_FILE = BASE_DIR / "token.json"
CREDENTIALS_FILE = BASE_DIR / "credentials.json"


def get_gmail_service():
    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE),
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


import base64


def get_unread_emails(service, max_results=5):
    """Fetch unread emails."""
    results = service.users().messages().list(
        userId="me",
        labelIds=["UNREAD"],
        maxResults=max_results
    ).execute()

    return results.get("messages", [])


def read_email(service, message_id):
    """Read a single email."""
    message = service.users().messages().get(
        userId="me",
        id=message_id,
        format="full"
    ).execute()

    headers = message["payload"]["headers"]

    subject = ""
    sender = ""

    for header in headers:
        if header["name"] == "Subject":
                subject = header["value"]

        elif header["name"] == "From":
                sender = header["value"]
    
    body = ""

    payload = message["payload"]

    if "parts" in payload:
        for part in payload["parts"]:
            if part["mimeType"] == "text/plain":
                data = part["body"]["data"]
                body = base64.urlsafe_b64decode(data).decode()
                break
    else:
        data = payload["body"].get("data", "")
        if data:
            body = base64.urlsafe_b64decode(data).decode()

    return {
    "id": message_id,
    "sender": sender,
    "subject": subject,
    "body": body
}

import base64
from email.mime.text import MIMEText


def create_draft(service, to, subject, body):

    # Extract only the email address
    _, email_address = parseaddr(to)
    """
    Creates a Gmail draft.
    """

    message = MIMEText(body)

    message["to"] = email_address
    message["subject"] = f"Re: {subject}"

    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    draft = {
        "message": {
            "raw": raw_message
        }
    }

    draft = (
        service.users()
        .drafts()
        .create(userId="me", body=draft)
        .execute()
    )

    return draft