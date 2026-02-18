# app/transcriber.py
from app.audio_processor import split_audio_bytes
from app.gemini_client import transcribe_chunk_audio

def transcribe_chunks(input_file: str) -> list[str]:
    """Transcribe audio menjadi list paragraf per chunk."""
    chunks = split_audio_bytes(input_file, chunk_sec=1200)
    paragraphs = []

    for i, chunk in enumerate(chunks, start=1):
        print(f"Transcribing chunk {i}/{len(chunks)}")
        text = transcribe_chunk_audio(chunk)
        text = " ".join(text.replace("\n", " ").replace("\r", " ").split())
        if text:
            paragraphs.append(text)

    return paragraphs
