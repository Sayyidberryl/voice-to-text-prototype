import os
from docx import Document

def generate_docx(paragraphs: list[str], output_path: str):
    """Buat DOCX dari list paragraf, tiap paragraf ada jarak."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    doc = Document()
    doc.add_heading("Hasil Transkripsi Audio", level=1)

    for para in paragraphs:
        doc.add_paragraph(para)

    doc.save(output_path)
    print(f"DOCX berhasil dibuat di {output_path}")
    return output_path
