# transcriber.py
from .audio_processor import split_audio_bytes
from .clients import gemini_client, whisper_client
import time
from .config import TRANSCRIBE_CLIENT

def transcribe_chunk_audio(audio_bytes: bytes, client: str = None, max_retries: int = 3, base_delay: float = 1.5) -> str:
    if client is None:
        client = TRANSCRIBE_CLIENT
    last_error = None
    for attempt in range(1, max_retries + 1):
        try:
            if client.lower() == "gemini":
                return gemini_client.transcribe(audio_bytes)
            elif client.lower() == "whisper":
                return whisper_client.transcribe(audio_bytes)
            else:
                raise ValueError(f"Unknown client: {client}")
        except Exception as e:
            last_error = e
            if attempt < max_retries:
                time.sleep(base_delay * (2 ** (attempt - 1)))
            else:
                raise RuntimeError(f"Transcription failed after {max_retries} retries") from last_error

def transcribe_chunks(input_file: str, client: str = None) -> list[str]:
    chunks = split_audio_bytes(input_file, chunk_sec=1200)
    paragraphs = []

    for i, chunk in enumerate(chunks, start=1):
        print(f"Transcribing chunk {i}/{len(chunks)} using {client or 'default client'}...")
        text = transcribe_chunk_audio(chunk, client=client)
        paras = [p.strip() for p in text.split("\n") if p.strip()]
        paragraphs.extend(paras)

    return paragraphs
