from google import genai
import os
from dotenv import load_dotenv
from pathlib import Path

# Loading .env logic
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(os.path.join(BASE_DIR, '.env'))

def get_gemini_response(prompt):
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    try:
        # Switching to Flash-Lite to avoid the 429 Error
        # This model is specifically designed for high-frequency chat apps
        response = client.models.generate_content(
            model="gemini-3.1-flash-lite-preview", 
            contents=prompt
        )
        return response.text
    except Exception as e:
        if "429" in str(e):
            return "Travo is taking a quick breather (Rate Limit). Please try again in 30 seconds!"
        return f"AI Error: {str(e)}"