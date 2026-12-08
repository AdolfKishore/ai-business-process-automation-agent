
import os
import smtplib
import ssl

from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv


# Load environment variables from project root
env_path = Path(__file__).resolve().parents[3] / ".env"
load_dotenv(dotenv_path=env_path)


# Read email configuration
EMAIL_ENABLED = (
    os.getenv("EMAIL_ENABLED", "false").lower() == "true"
)

SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))

SMTP_USERNAME = os.getenv("SMTP_USERNAME")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

SENDER_EMAIL = os.getenv("SENDER_EMAIL")
SUPPORT_EMAIL = os.getenv("SUPPORT_EMAIL")


def send_email(to_email: str, subject: str, body: str):

    # Check whether email notifications are enabled
    if not EMAIL_ENABLED:
        return {
            "sent": False,
            "reason": "Email notifications are disabled"
        }

    # Check required configuration
    if not all([
        SMTP_USERNAME,
        SMTP_PASSWORD,
        SENDER_EMAIL
    ]):
        raise ValueError(
            "Email configuration is incomplete. Check your .env file."
        )

    # Create email message
    message = EmailMessage()

    message["From"] = SENDER_EMAIL
    message["To"] = to_email
    message["Subject"] = subject

    message.set_content(body)

    # Establish secure SMTP connection
    context = ssl.create_default_context()

    with smtplib.SMTP(
        SMTP_HOST,
        SMTP_PORT,
        timeout=20
    ) as server:

        server.ehlo()

        server.starttls(context=context)

        server.ehlo()

        server.login(
            SMTP_USERNAME,
            SMTP_PASSWORD
        )

        server.send_message(message)

    return {
        "sent": True,
        "recipient": to_email,
        "subject": subject
    }
