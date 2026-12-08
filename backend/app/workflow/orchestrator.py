
import logging

from app.services.ai_service import analyze_inquiry
from app.services.email_service import send_email, SUPPORT_EMAIL

from app.database.database import (
    create_inquiry as save_inquiry
)


# Configure application logging
logger = logging.getLogger(__name__)


class AIAnalysisError(Exception):
    pass


class DatabaseSaveError(Exception):
    pass


# Safely attempt email delivery
def attempt_email(recipient, subject, body):

    try:

        result = send_email(
            to_email=recipient,
            subject=subject,
            body=body
        )

        return result

    except Exception:

        logger.exception(
            "Email delivery failed for recipient: %s",
            recipient
        )

        return {
            "sent": False,
            "reason": "Email delivery failed. Check server logs."
        }


# Main inquiry automation workflow
def process_customer_inquiry(
    customer_name,
    email,
    message
):

    # STEP 1: Analyze customer inquiry using Gemini
    try:

        analysis = analyze_inquiry(
            customer_name=customer_name,
            message=message
        )

    except Exception as error:

        logger.exception("Gemini inquiry analysis failed")

        raise AIAnalysisError(
            "AI analysis could not be completed"
        ) from error


    # STEP 2: Save customer inquiry and AI analysis
    try:

        saved_record = save_inquiry(
            customer_name=customer_name,
            email=email,
            message=message,
            category=analysis["category"],
            priority=analysis["priority"],
            suggested_response=analysis["suggested_response"]
        )

    except Exception as error:

        logger.exception("Database save failed")

        raise DatabaseSaveError(
            "Inquiry could not be saved"
        ) from error


    inquiry_id = saved_record["id"]

    category = analysis["category"]
    priority = analysis["priority"]
    suggested_response = analysis["suggested_response"]


    # STEP 3: Prepare customer acknowledgment
    customer_subject = (
        f"We received your inquiry #{inquiry_id}"
    )

    customer_body = f"""
Hello {customer_name},

Thank you for contacting us.

We have successfully received your inquiry.

Reference ID: {inquiry_id}

Your inquiry has been categorized as:
{category}

Our support team will review your request
and follow up with you.

This is an automated acknowledgment.
It is not the final resolution of your issue.

Thank you,
Customer Support Team
"""


    # STEP 4: Send customer acknowledgment
    customer_email_result = attempt_email(
        recipient=email,
        subject=customer_subject,
        body=customer_body
    )


    # STEP 5: Prepare internal support notification
    support_subject = (
        f"[{priority.upper()} PRIORITY] "
        f"New Inquiry #{inquiry_id} - {category}"
    )

    support_body = f"""
NEW CUSTOMER INQUIRY

Inquiry ID: {inquiry_id}

Customer Name: {customer_name}
Customer Email: {email}

Category: {category}
Priority: {priority}

Customer Message:
{message}

AI-GENERATED SUGGESTED RESPONSE:
{suggested_response}

ACTION REQUIRED:
Please review the inquiry and AI suggestion
before responding to the customer.

AI-generated content must be reviewed by
the support team before it is sent.

Regards,
AI Business Process Automation Agent
"""


    # STEP 6: Notify internal support team
    if SUPPORT_EMAIL:

        support_email_result = attempt_email(
            recipient=SUPPORT_EMAIL,
            subject=support_subject,
            body=support_body
        )

    else:

        support_email_result = {
            "sent": False,
            "reason": "SUPPORT_EMAIL is not configured"
        }


    # STEP 7: Return the complete workflow result
    return {

        "status": "success",

        "message": "Inquiry processed successfully!",

        "inquiry": saved_record,

        "automation": {

            "ai_analysis": "completed",

            "database_storage": "completed",

            "customer_acknowledgment": customer_email_result,

            "support_notification": support_email_result

        }

    }
