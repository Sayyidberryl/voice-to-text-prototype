# Voice-to-Text Prototype

## 📌 Overview
Project ini adalah prototipe untuk **mengubah video/audio menjadi teks** menggunakan **Gemini 2.5-Flash** API.
Pipeline mencakup:
1. Extract audio dari video (`mp4/mov/m4a`)
2. Convert audio ke WAV mono 16kHz
3. Split audio menjadi chunk sesuai batas ukuran API
4. Kirim chunk ke Gemini 2.5-Flash untuk **transkripsi** (mode `description` atau `speaker`)
5. Gabungkan hasil menjadi teks akhir
6. ✨ **[NEW]** Generate ringkasan otomatis menggunakan LLM

---

## 🗂 Project Structure
```
voice-to-text-prototype/
├─ app/
│  ├─ main.py          # Entry point (mendukung mode description & speaker)
│  ├─ transcriber.py   # Logic split & loop transcribe
│  ├─ gemini_client.py # Wrapper Gemini API (prompt berbeda per mode)
│  ├─ audio_processor.py # Extract audio ke WAV mono 16kHZ
│  ├─ summarizer.py    # ✨ NEW: Auto summary dengan chunking
│  ├─ pdf_generator.py # Pembuat pdf
│  ├─ docx_generator.py # Pembuat docx
│  ├─ txt_generator.py # Pembuat txt
│  ├─ config.py        # Configuration (termasuk TRANSCRIPTION_MODE)
├─ input/              # Temp file untuk mp4/mp3
├─ temp/               # Temp audio & chunks
├─ output/             # Hasil transkripsi
│  ├─ laporan.pdf/.txt/.docx         # Output mode description
│  └─ laporan_speaker.pdf/.txt/.docx # Output mode speaker
├─ .env                # API key dan config
├─ README.md
└─ SUMMARY_FEATURE.md  # ✨ Dokumentasi fitur ringkasan
```

---

## ⚙️ Configuration (`.env`)
```dotenv
GEMINI_API_KEY=YOUR_API_KEY_HERE
CHUNK_DURATION_MINUTES=20

# 🎙 Transcription Mode
TRANSCRIPTION_MODE=description

# ✨ Summary Configuration
ENABLE_SUMMARY=true
SUMMARY_TYPE=bullet
MAX_TOKENS_PER_CHUNK=30000
```

- **GEMINI_API_KEY** → API key Gemini 2.5-Flash  
- **CHUNK_DURATION_MINUTES** → durasi tiap audio chunk (default: 20 menit)
- **TRANSCRIPTION_MODE** → mode transkripsi: `description` atau `speaker` (default: `description`)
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
- Kirim ke Gemini 2.5-Flash untuk transkripsi sesuai mode yang dipilih
- ✨ **Generate ringkasan otomatis** (jika `ENABLE_SUMMARY=true`)
- Simpan hasil gabungan di folder `output/`

### 🎙 Transcription Modes

Mode dapat diatur melalui parameter `mode` di `main.py` atau variabel `TRANSCRIPTION_MODE` di `config.py`:

| Mode | Deskripsi | Output File |
|------|-----------|-------------|
| `description` | Transkripsi naratif tanpa label speaker, teks bersih dan mudah dibaca | `laporan.pdf/.txt/.docx` |
| `speaker` | Transkripsi dengan deteksi pergantian speaker, format `[SPEAKER X]: <teks>` | `laporan_speaker.pdf/.txt/.docx` |

**Contoh penggunaan via kode:**
```python
from app.main import run

# Mode description (narasi bersih)
run("input/rapat.mp4", mode="description")

# Mode speaker (deteksi pembicara)
run("input/podcast.mp4", mode="speaker")
```

---

## 📝 Example

**Mode `description`:**
```
Input: input/rapat.mp4
Output: 
  - output/laporan.pdf (dengan ringkasan)
  - output/laporan.txt (dengan ringkasan)
  - output/laporan.docx (dengan ringkasan)
```

**Mode `speaker`:**
```
Input: input/podcast_30menit.mp4
Output: 
  - output/laporan_speaker.pdf (dengan label speaker & ringkasan)
  - output/laporan_speaker.txt (dengan label speaker & ringkasan)
  - output/laporan_speaker.docx (dengan label speaker & ringkasan)
```

Log transkripsi:
```
Mode: speaker
Validating file...
Transcribing chunk 1/3
Transcribing chunk 2/3
...
Generating bullet summary...
Summary generated successfully!
Generating PDF...
Generating TXT...
Generating DOCX...
DONE → output/laporan_speaker.pdf, output/laporan_speaker.txt, output/laporan_speaker.docx
```

Contoh output mode `speaker`:
```
[SPEAKER 1]: Selamat pagi, hari ini kita akan membahas laporan kuartalan.

[SPEAKER 2]: Terima kasih. Izinkan saya memaparkan hasilnya.

[SPEAKER 1]: Silakan, kami siap mendengarkan.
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
    ├─ Mode "description" → Teks naratif bersih
    └─ Mode "speaker"    → [SPEAKER X]: <teks>
    ↓
[Combine Text] 
    ↓
✨ [Auto Summary (LLM)] ← NEW!
    ↓
[Output PDF/TXT/DOCX with Summary]
    ├─ laporan.pdf/.txt/.docx          (description)
    └─ laporan_speaker.pdf/.txt/.docx  (speaker)
```

---

## ✨ Features

### Core Features:
- ✅ Video/Audio to Text transcription
- ✅ Multi-format support (MP4, MP3, WAV, etc.)
- ✅ Automatic audio chunking
- ✅ Retry mechanism for reliability
- ✅ Multiple output formats (PDF, TXT, DOCX)

### 🎙 Transcription Modes:
- ✅ **Mode `description`** → Transkripsi naratif, teks bersih tanpa label speaker
- ✅ **Mode `speaker`** → Deteksi pergantian speaker otomatis dengan format `[SPEAKER X]`
- ✅ Nama file output berbeda per mode (`laporan.pdf` vs `laporan_speaker.pdf`)
- ✅ Mode dapat dipilih via parameter kode atau `config.py`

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

