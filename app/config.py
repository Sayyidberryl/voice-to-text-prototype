import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
CHUNK_DURATION_MINUTES = int(os.getenv("CHUNK_DURATION_MINUTES", 20))

# Summarizer Configuration
ENABLE_SUMMARY = os.getenv("ENABLE_SUMMARY", "true").lower() == "true"
SUMMARY_TYPE = os.getenv("SUMMARY_TYPE", "bullet")  # bullet or executive
MAX_TOKENS_PER_CHUNK = int(os.getenv("MAX_TOKENS_PER_CHUNK", 30000))

# File Validation
MAX_FILE_SIZE_MB = int(os.getenv("MAX_FILE_SIZE_MB", 80))

TEMP_DIR = "temp"
CHUNK_DIR = f"{TEMP_DIR}/chunks"
OUTPUT_DIR = "output"
