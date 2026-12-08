
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.schemas.ai_analysis import InquiryAnalysis


# Load environment variables from the project root
env_path = Path(__file__).resolve().parents[3] / ".env"
load_dotenv(dotenv_path=env_path)


# Read Gemini configuration
api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")


# Initialize Gemini client
client = genai.Client(api_key=api_key)


def analyze_inquiry(customer_name: str, message: str):

    prompt = f"""
    You are an AI customer support assistant
    for a laptop company.

    Analyze the customer inquiry below.

    Customer name: {customer_name}
    Customer message: {message}

    Your tasks:

    1. Categorize the inquiry as:
       Technical Support, Sales, Billing, or General Inquiry.

    2. Assign a priority:
       Low, Medium, or High.

    3. Generate a professional and helpful
       response for the customer.

    Only use the provided information.
    Do not invent company policies, prices,
    warranties, or actions already completed.
    """

    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=InquiryAnalysis
        )
    )

    if response.parsed is None:
        raise ValueError("Gemini returned no structured analysis")

    return response.parsed.model_dump()
