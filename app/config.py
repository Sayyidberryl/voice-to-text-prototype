import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
CHUNK_DURATION_MINUTES = int(os.getenv("CHUNK_DURATION_MINUTES", 20))
TRANSCRIBE_CLIENT = "gemini"

TEMP_DIR = "temp"
CHUNK_DIR = f"{TEMP_DIR}/chunks"
OUTPUT_DIR = "output"
