# app/docx_generator.py
import os
from docx import Document

def generate_docx(paragraphs: list[str], output_path: str, summary: str = None):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    doc = Document()
    doc.add_heading("Hasil Transkripsi Audio", level=1)

    # Tambahkan ringkasan jika ada
    if summary:
        doc.add_heading("Ringkasan", level=2)
        doc.add_paragraph(summary)
        doc.add_heading("Transkrip Lengkap", level=2)

    for para in paragraphs:
        doc.add_paragraph(para)

    doc.save(output_path)
    print(f"DOCX berhasil dibuat di {output_path}")
    return output_path
