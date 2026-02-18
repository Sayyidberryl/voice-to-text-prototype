import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
GEMINI_CLIENT = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def transcribe(audio_bytes: bytes) -> str:
    response = GEMINI_CLIENT.models.generate_content(
        model="gemini-2.5-flash",
        contents=[{
            "role": "user",
            "parts": [
                {"text": "Transkrip audio ini ke bahasa Indonesia menjadi paragraf naratif yang alami, mudah dibaca, dan rapi."},
                {"inline_data": {"mime_type": "audio/wav", "data": audio_bytes}}
            ]
        }],
    )
    return response.text.strip()
