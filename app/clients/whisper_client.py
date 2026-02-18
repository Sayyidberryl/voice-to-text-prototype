import os
import tempfile
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def transcribe(audio_bytes: bytes) -> str:
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        tmp.write(audio_bytes)
        tmp.flush()
        tmp_path = tmp.name

    # panggil model transkripsi yang valid
    response = client.audio.transcriptions.create(
        file=open(tmp_path, "rb"),
        model="gpt-4o-transcribe",   # model yang didukung
        response_format="text"
    )

    try:
        os.remove(tmp_path)
    except Exception:
        pass

    return response.text
