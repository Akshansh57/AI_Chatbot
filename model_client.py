# model_client.py

import os
from google import genai
from google.genai import types  # for config if needed
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
TEMPERATURE = float(os.getenv("GEMINI_TEMPERATURE", 0.2))

# Initialize client — pass api_key param
client = genai.Client(api_key=API_KEY)

def call_model(prompt: str, system_instruction: str | None = None) -> str:
    """Send a prompt to Gemini and return the response text."""

    config = types.GenerateContentConfig(
        temperature=TEMPERATURE
    )
    if system_instruction:
        config.system_instruction = system_instruction

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=config
    )
    return response.text.strip()
