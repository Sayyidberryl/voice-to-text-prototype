import os
import mimetypes
from pathlib import Path
from app.config import MAX_FILE_SIZE_MB

# Allowed formats
ALLOWED_EXTENSIONS = {'.mp3', '.wav', '.m4a', '.mp4', '.mov'}
ALLOWED_MIME_TYPES = {
    'audio/mpeg',      # mp3
    'audio/wav',       # wav
    'audio/x-wav',     # wav alternative
    'audio/mp4',       # m4a
    'audio/x-m4a',     # m4a alternative
    'video/mp4',       # mp4
    'video/quicktime'  # mov
}

class FileValidationError(Exception):
    """Custom exception for file validation errors"""
    pass

def validate_file(file_path: str) -> None:
    """
    Validate file extension, mime type, and size.
    Raises FileValidationError if validation fails.
    """
    path = Path(file_path)
    
    # Check if file exists
    if not path.exists():
        raise FileValidationError(f"File tidak ditemukan: {file_path}")
    
    # Validate extension
    extension = path.suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise FileValidationError(
            f"Format file tidak didukung: {extension}. "
            f"Format yang diizinkan: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # Validate mime type
    mime_type, _ = mimetypes.guess_type(file_path)
    if mime_type not in ALLOWED_MIME_TYPES:
        raise FileValidationError(
            f"Tipe MIME tidak valid: {mime_type}. "
            f"File mungkin corrupt atau format tidak sesuai."
        )
    
    # Validate file size
    file_size_mb = path.stat().st_size / (1024 * 1024)
    if file_size_mb > MAX_FILE_SIZE_MB:
        raise FileValidationError(
            f"Ukuran file terlalu besar: {file_size_mb:.2f}MB. "
            f"Maksimum: {MAX_FILE_SIZE_MB}MB"
        )
    
    print(f"[OK] File valid: {path.name} ({file_size_mb:.2f}MB, {mime_type})")
