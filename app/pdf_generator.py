from fpdf import FPDF

def generate_pdf(paragraphs: list[str], output_path: str):
    """Buat PDF dari list paragraf, tiap paragraf ada jarak."""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=11)

    for para in paragraphs:
        pdf.multi_cell(0, 8, para)
        pdf.ln(4)

    pdf.output(output_path)
    print(f"PDF berhasil dibuat di {output_path}")
