from app.audio_processor import split_audio_bytes
from app.gemini_client import transcribe_chunk_audio

def transcribe_chunks(input_file: str, mode: str = "description") -> list[str]:
    chunks = split_audio_bytes(input_file, chunk_sec=1200)
    paragraphs = []

    for i, chunk in enumerate(chunks, start=1):
        print(f"Transcribing chunk {i}/{len(chunks)}")
        text = transcribe_chunk_audio(chunk, mode=mode)

        paras = [p.strip() for p in text.split("\n") if p.strip()]
        paragraphs.extend(paras)

    return paragraphs