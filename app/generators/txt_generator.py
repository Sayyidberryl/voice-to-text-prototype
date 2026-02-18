import os

def generate_txt(paragraphs: list[str], output_path: str):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        for para in paragraphs:
            f.write(para + "\n\n")

    print(f"TXT berhasil dibuat di {output_path}")
    return output_path
