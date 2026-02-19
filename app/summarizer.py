from app.gemini_client import generate_summary
from typing import Literal

def split_text_by_tokens(text: str, max_tokens: int = 30000) -> list[str]:
    """Split teks menjadi chunks berdasarkan estimasi token (4 char ≈ 1 token)"""
    max_chars = max_tokens * 4
    words = text.split()
    chunks = []
    current_chunk = []
    current_length = 0
    
    for word in words:
        word_length = len(word) + 1
        if current_length + word_length > max_chars and current_chunk:
            chunks.append(" ".join(current_chunk))
            current_chunk = [word]
            current_length = word_length
        else:
            current_chunk.append(word)
            current_length += word_length
    
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    return chunks

def summarize_text(
    paragraphs: list[str],
    summary_type: Literal["bullet", "executive"] = "bullet",
    max_tokens_per_chunk: int = 30000
) -> str:
    """
    Ringkas teks dengan strategi chunking otomatis.
    - Jika teks pendek: langsung ringkas
    - Jika teks panjang: split → ringkas per bagian → gabung → final summary
    """
    full_text = "\n\n".join(paragraphs)
    
    # Estimasi: 1 token ≈ 4 karakter
    estimated_tokens = len(full_text) // 4
    
    # Jika teks cukup pendek, langsung ringkas
    if estimated_tokens <= max_tokens_per_chunk:
        print("Generating summary...")
        return generate_summary(full_text, summary_type)
    
    # Teks terlalu panjang → chunking strategy
    print(f"Text too long (~{estimated_tokens} tokens). Using chunking strategy...")
    chunks = split_text_by_tokens(full_text, max_tokens_per_chunk)
    print(f"Split into {len(chunks)} chunks")
    
    # Ringkas per chunk
    partial_summaries = []
    for i, chunk in enumerate(chunks, 1):
        print(f"Summarizing chunk {i}/{len(chunks)}...")
        summary = generate_summary(chunk, summary_type)
        partial_summaries.append(summary)
    
    # Gabungkan partial summaries
    combined = "\n\n".join(partial_summaries)
    
    # Jika hasil gabungan masih terlalu panjang, lakukan final summarization
    if len(combined) // 4 > max_tokens_per_chunk:
        print("Performing final summarization...")
        return generate_summary(combined, summary_type)
    
    return combined
