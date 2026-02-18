import os
import subprocess
import imageio_ffmpeg

TEMP_DIR = "temp_audio"
os.makedirs(TEMP_DIR, exist_ok=True)

ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()


def extract_audio(input_file: str) -> str:
    """
    Support: mp4, mp3, wav, m4a
    Output: wav (mono, 16kHz)
    """
    output_wav = os.path.join(TEMP_DIR, "full.wav")

    subprocess.run([
        ffmpeg,
        "-y",
        "-i", input_file,
        "-vn",
        "-ac", "1",
        "-ar", "16000",
        "-f", "wav",
        output_wav
    ], check=True)

    return output_wav


def split_audio(audio_path: str, chunk_sec: int = 1200):
    """
    Split wav into chunks for Gemini STT
    """
    chunks = []

    result = subprocess.run(
        [ffmpeg, "-i", audio_path],
        stderr=subprocess.PIPE,
        text=True
    )

    import re
    match = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", result.stderr)
    if not match:
        raise RuntimeError("Cannot read audio duration")

    h, m, s = map(float, match.groups())
    duration = h * 3600 + m * 60 + s

    start = 0
    idx = 0
    while start < duration:
        out = os.path.join(TEMP_DIR, f"chunk_{idx}.wav")

        subprocess.run([
            ffmpeg,
            "-y",
            "-i", audio_path,
            "-ss", str(start),
            "-t", str(chunk_sec),
            out
        ], check=True)

        chunks.append(out)
        start += chunk_sec
        idx += 1

    return chunks
def split_audio_bytes(input_file: str, chunk_sec: int = 1200):
    """
    High level helper:
    input: mp3 / mp4 / wav
    output: list of audio bytes (wav)
    """

    # 1. extract to wav
    wav_path = extract_audio(input_file)

    # 2. split wav
    chunk_files = split_audio(wav_path, chunk_sec)

    # 3. read bytes
    chunks_bytes = []
    for path in chunk_files:
        with open(path, "rb") as f:
            chunks_bytes.append(f.read())

    return chunks_bytes