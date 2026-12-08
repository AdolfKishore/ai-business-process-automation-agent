
from app.services.email_service import (
    send_email,
    SUPPORT_EMAIL
)


def main():

    if not SUPPORT_EMAIL:
        raise ValueError(
            "Please configure SUPPORT_EMAIL in .env"
        )

    result = send_email(
        to_email=SUPPORT_EMAIL,
        subject="Day 5 - Email Service Test",
        body="""
Hello!

This is a test email from the
AI Business Process Automation Agent.

The SMTP email service is working successfully.

Regards,
AI Business Process Automation Agent
        """
    )

    print("Email test result:")
    print(result)


if __name__ == "__main__":
    main()
