import os
from app.transcriber import transcribe_chunks
from app.summarizer import summarize_text
from app.file_validator import validate_file, FileValidationError
from app.pdf_generator import generate_pdf
from app.docx_generator import generate_docx
from app.txt_generator import generate_txt
from app.config import OUTPUT_DIR, ENABLE_SUMMARY, SUMMARY_TYPE, MAX_TOKENS_PER_CHUNK

def run(input_file: str):
    try:
        # Validate file first
        print("Validating file...")
        validate_file(input_file)
        
        print("\nTranscribing...")
        full_text = transcribe_chunks(input_file)

        # Generate summary jika diaktifkan
        summary = None
        if ENABLE_SUMMARY:
            print(f"\nGenerating {SUMMARY_TYPE} summary...")
            summary = summarize_text(full_text, SUMMARY_TYPE, MAX_TOKENS_PER_CHUNK)
            print("Summary generated successfully!")

        os.makedirs(OUTPUT_DIR, exist_ok=True)
        output_pdf = f"{OUTPUT_DIR}/laporan.pdf"
        output_txt = f"{OUTPUT_DIR}/laporan.txt"
        output_docx = f"{OUTPUT_DIR}/laporan.docx"

        print("\nGenerating PDF...")
        generate_pdf(full_text, output_pdf, summary)
        
        print("Generating TXT...")
        generate_txt(full_text, output_txt, summary)
        
        print("Generating DOCX...")
        generate_docx(full_text, output_docx, summary)

        print(f"\nDONE → {output_pdf}, {output_txt}, {output_docx}")
        
    except FileValidationError as e:
        print(f"\n[X] VALIDATION ERROR: {e}")
        return False
    except Exception as e:
        print(f"\n[X] ERROR: {e}")
        return False
    
    return True

if __name__ == "__main__":
    run("input/tirta.mp3")
