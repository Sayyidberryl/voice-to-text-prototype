import os
from app.transcriber import transcribe_chunks
from app.generators.pdf_generator import generate_pdf
from app.generators.docx_generator import generate_docx
from app.generators.txt_generator import generate_txt
from app.config import OUTPUT_DIR

def run(input_file: str):
    print("Transcribing...")
    full_text = transcribe_chunks(input_file)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_pdf = f"{OUTPUT_DIR}/laporan.pdf"
    output_txt = f"{OUTPUT_DIR}/laporan.txt"
    output_docx = f"{OUTPUT_DIR}/laporan.docx"

    print("Generating PDF...")
    generate_pdf(full_text, output_pdf)
    
    print("Generating TXT...")
    generate_txt(full_text, output_txt)
    
    print("Generating DOCX...")
    generate_docx(full_text, output_docx)

    print(f"DONE → {output_pdf},{output_txt},{output_docx} ")

if __name__ == "__main__":
    run("input/python_audio.mp3")
