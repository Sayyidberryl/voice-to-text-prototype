# Voice-to-Text Prototype

## 📌 Overview
Project ini adalah prototipe untuk **mengubah video/audio menjadi teks** menggunakan **Gemini 2.5-Flash** API.
Pipeline mencakup:
1. Extract audio dari video (`mp4/mov/m4a`)
2. Convert audio ke WAV mono 16kHz
3. Split audio menjadi chunk sesuai batas ukuran API
4. Kirim chunk ke Gemini 2.5-Flash untuk **transkripsi**
5. Gabungkan hasil menjadi teks akhir
6. ✨ **[NEW]** Generate ringkasan otomatis menggunakan LLM

---

## 🗂 Project Structure
```
voice-to-text-prototype/
├─ app/
│  ├─ main.py          # Entry point
│  ├─ transcriber.py   # Logic split & loop transcribe
│  ├─ gemini_client.py # Wrapper Gemini API
│  ├─ audio_processor.py # Extract audio ke WAV mono 16kHZ
│  ├─ summarizer.py    # ✨ NEW: Auto summary dengan chunking
│  ├─ pdf_generator.py # Pembuat pdf
│  ├─ docx_generator.py # Pembuat docx
│  ├─ txt_generator.py # Pembuat txt
│  ├─ config.py        # Configuration
├─ input/              # Temp file untuk mp4/mp3
├─ temp/               # Temp audio & chunks
├─ output/             # Hasil transkripsi
├─ .env                # API key dan config
├─ README.md
└─ SUMMARY_FEATURE.md  # ✨ Dokumentasi fitur ringkasan
```

---

## ⚙️ Configuration (`.env`)
```dotenv
GEMINI_API_KEY=YOUR_API_KEY_HERE
CHUNK_DURATION_MINUTES=20

# ✨ Summary Configuration
ENABLE_SUMMARY=true
SUMMARY_TYPE=bullet
MAX_TOKENS_PER_CHUNK=30000
```

- **GEMINI_API_KEY** → API key Gemini 2.5-Flash  
- **CHUNK_DURATION_MINUTES** → durasi tiap audio chunk (default: 20 menit)
- **ENABLE_SUMMARY** → aktifkan ringkasan otomatis (true/false)
- **SUMMARY_TYPE** → tipe ringkasan: `bullet` atau `executive`
- **MAX_TOKENS_PER_CHUNK** → batas token per chunk untuk summarization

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
- ✨ **Generate ringkasan otomatis** (jika `ENABLE_SUMMARY=true`)
- Simpan hasil gabungan di folder `output/`

---

## 📝 Example
```
Input: input/c.mp4
Output: 
  - output/laporan.pdf (dengan ringkasan)
  - output/laporan.txt (dengan ringkasan)
  - output/laporan.docx (dengan ringkasan)
```

Log transkripsi:
```
Transcribing chunk 1/3
Transcribing chunk 2/3
...
Generating bullet summary...
Summary generated successfully!
Generating PDF...
Generating TXT...
Generating DOCX...
DONE → output/laporan.pdf, output/laporan.txt, output/laporan.docx
```

---

## ⚡ Notes & Tips
- **Chunking**: Pastikan chunk cukup kecil (<20 MB).
- **Audio format**: WAV 16kHz mono. FFmpeg otomatis handle conversion.
- **Retries**: Transcribe otomatis retry 3x saat server disconnect.
- **Environment**: Simpan API key di `.env` agar aman.
- ✨ **Summary**: Lihat [SUMMARY_FEATURE.md](SUMMARY_FEATURE.md) untuk detail fitur ringkasan

---

## 🖼 Visual Flow
```
[Video/Audio Input] 
    ↓
[Extract Audio WAV 16kHz Mono] 
    ↓
[Split into Chunks] 
    ↓
[Gemini 2.5-Flash Transcribe] 
    ↓
[Combine Text] 
    ↓
✨ [Auto Summary (LLM)] ← NEW!
    ↓
[Output PDF/TXT/DOCX with Summary]
```

---

## ✨ Features

### Core Features:
- ✅ Video/Audio to Text transcription
- ✅ Multi-format support (MP4, MP3, WAV, etc.)
- ✅ Automatic audio chunking
- ✅ Retry mechanism for reliability
- ✅ Multiple output formats (PDF, TXT, DOCX)

### NEW - Auto Summary:
- ✅ Automatic text summarization using LLM
- ✅ Two summary types: Bullet points & Executive summary
- ✅ Smart chunking for long texts
- ✅ Configurable via `.env`
- ✅ Integrated into all output formats

---

## 🔒 Security Best Practices
- ✅ API keys stored in `.env` (not committed to Git)
- ✅ Environment variables for sensitive data
- ✅ Retry mechanism with exponential backoff
- ✅ Error handling and validation
- ✅ Type hints for code safety

