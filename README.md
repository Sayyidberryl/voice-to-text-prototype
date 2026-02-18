# Voice-to-Text Prototype

## 📌 Overview
Project ini adalah prototipe untuk **mengubah video/audio menjadi teks** menggunakan **Gemini 2.5-Flash** API.
Pipeline mencakup:
1. Extract audio dari video (`mp4/mov/m4a`)
2. Convert audio ke WAV mono 16kHz
3. Split audio menjadi chunk sesuai batas ukuran API
4. Kirim chunk ke Gemini 2.5-Flash untuk **transkripsi**
5. Gabungkan hasil menjadi teks akhir

---

## 🗂 Project Structure
```
voice-to-text-prototype/
├─ app/
│  ├─ main.py          # Entry point
│  ├─ transcriber.py   # Logic split & loop transcribe
│  ├─ gemini_client.py # Wrapper Gemini API
│  ├─ audio_processor.py # Extract audio ke WAV mono 16kHZ
│  ├─ pdf_generator.py # Pembuat pdf
│  ├─ docx_generator.py # Pembuat docx
│  ├─ txt_generator.py # Pembuat txt
├─ input/              # Temp file untuk mp4/mp3
├─ temp/               # Temp audio & chunks
├─ output/             # Hasil transkripsi
├─ .env                # API key dan config
└─ README.md
```

---

## ⚙️ Configuration (`.env`)
```dotenv
GEMINI_API_KEY=YOUR_API_KEY_HERE
CHUNK_DURATION_MINUTES=20
```

- **GEMINI_API_KEY** → API key Gemini 2.5-Flash  
- **CHUNK_DURATION_MINUTES** → durasi tiap audio chunk (default: 20 menit)

---

## 🛠 Installation
```bash
# Clone repo
git clone https://github.com/Sayyidberryl/voice-to-text-prototype.git
cd voice-to-text-prototype

# Buat VENV
conda create -n transkrip python=3.12
conda activate transkrip

# Install requirements
pip install -r requirements.txt
```

`requirements.txt` minimal:
```
imageio-ffmpeg
google-genai
python-dotenv
httpx
```

---

## 🎬 Usage

1. Masukkan file video/audio ke folder `input/`
2. Jalankan main script:
```bash
python -m app.main
```

Script akan:
- Extract audio WAV 16kHz mono
- Split audio menjadi chunk (sesuai config `.env`)
- Kirim ke Gemini 2.5-Flash untuk transkripsi
- Simpan hasil gabungan di folder `output/`

---

## 📝 Example
```
Input: input/c.mp4
Output: output/c_transcript.pdf
```

Log transkripsi:
```
Transcribing chunk 1/3
Transcribing chunk 2/3
...
Transcription finished. Saved to output/c_transcript.txt
```

---

## ⚡ Notes & Tips
- **Chunking**: Pastikan chunk cukup kecil (<20 MB).
- **Audio format**: WAV 16kHz mono. FFmpeg otomatis handle conversion.
- **Retries**: Transcribe otomatis retry 3x saat server disconnect.
- **Environment**: Simpan API key di `.env` agar aman.

---

## 🖼 Optional Visual Flow
```
[Video/Audio Input] -> [Extract Audio WAV 16kHz Mono] -> [Split into Chunks] -> [Gemini 2.5-Flash Transcribe] -> [Combine Text] -> [Output TXT]
```

