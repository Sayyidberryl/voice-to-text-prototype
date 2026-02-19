from google import genai
import os
import time
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


def transcribe_chunk_audio(
    audio_bytes: bytes,
    max_retries: int = 3,
    base_delay: float = 1.5
) -> str:
    last_error = None

    for attempt in range(1, max_retries + 1):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[{
                    "role": "user",
                    "parts": [
                        {"text": "Transkrip audio ini ke bahasa Indonesia menjadi paragraf naratif yang alami, mudah dibaca, dan rapi."},
                        {
                            "inline_data": {
                                "mime_type": "audio/wav",
                                "data": audio_bytes
                            }
                        }
                    ]
                }
                          ],
            )

            if not response.text:
                raise RuntimeError("Empty response")

            return response.text.strip()

        except Exception as e:
            last_error = e
            if attempt < max_retries:
                sleep_time = base_delay * (2 ** (attempt - 1))
                time.sleep(sleep_time)
            else:
                raise RuntimeError(
                    f"Gemini failed after {max_retries} retries"
                ) from last_error


def generate_summary(
    text: str,
    summary_type: Literal["bullet", "executive"] = "bullet",
    max_retries: int = 3,
    base_delay: float = 1.5
) -> str:
    """Generate summary menggunakan Gemini LLM"""
    
    prompts = {
        "bullet": "Buatkan ringkasan dalam bentuk bullet points (poin-poin penting) dari teks berikut. Gunakan bahasa Indonesia yang jelas dan ringkas:",
        "executive": "Buatkan executive summary dalam bentuk paragraf naratif yang komprehensif dari teks berikut. Gunakan bahasa Indonesia yang profesional:"
    }
    
    prompt = prompts.get(summary_type, prompts["bullet"])
    last_error = None

    for attempt in range(1, max_retries + 1):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"{prompt}\n\n{text}"
            )

            if not response.text:
                raise RuntimeError("Empty response")

            return response.text.strip()

        except Exception as e:
            last_error = e
            if attempt < max_retries:
                sleep_time = base_delay * (2 ** (attempt - 1))
                time.sleep(sleep_time)
            else:
                raise RuntimeError(
                    f"Summary generation failed after {max_retries} retries"
                ) from last_error
