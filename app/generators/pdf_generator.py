from fpdf import FPDF

def generate_pdf(paragraphs: list[str], output_path: str, summary: str = None):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("helvetica", size=11)

    # Tambahkan ringkasan jika ada
    if summary:
        pdf.set_font("helvetica", "B", 14)
        pdf.cell(0, 10, "RINGKASAN", ln=True)
        pdf.ln(2)
        pdf.set_font("helvetica", size=11)
        pdf.multi_cell(0, 8, summary)
        pdf.ln(8)
        pdf.set_font("helvetica", "B", 14)
        pdf.cell(0, 10, "TRANSKRIP LENGKAP", ln=True)
        pdf.ln(2)
        pdf.set_font("helvetica", size=11)

    for para in paragraphs:
        pdf.multi_cell(0, 8, para)
        pdf.ln(4)

    pdf.output(output_path)
    print(f"PDF berhasil dibuat di {output_path}")
