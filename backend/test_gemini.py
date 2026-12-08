
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load the .env file from the main project folder
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


# Read API key and model name
api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


if not api_key:
    raise ValueError("GEMINI_API_KEY was not found in the .env file")


# Create Gemini client
client = genai.Client(api_key=api_key)


# Send a simple test prompt
response = client.models.generate_content(
    model=model_name,
    contents="Reply with exactly: Gemini connection successful!"
)


print("Gemini response:")
print(response.text)
