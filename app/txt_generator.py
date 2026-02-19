import os

def generate_txt(paragraphs: list[str], output_path: str, summary: str = None):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        # Tambahkan ringkasan jika ada
        if summary:
            f.write("=" * 60 + "\n")
            f.write("RINGKASAN\n")
            f.write("=" * 60 + "\n\n")
            f.write(summary + "\n\n")
            f.write("=" * 60 + "\n")
            f.write("TRANSKRIP LENGKAP\n")
            f.write("=" * 60 + "\n\n")
        
        for para in paragraphs:
            f.write(para + "\n\n")

    print(f"TXT berhasil dibuat di {output_path}")
    return output_path
