import os
from app.core.config import settings

def validate_file_extension(filename: str) -> bool:
    ext = filename.split(".")[-1].lower()
    return ext in settings.ALLOWED_EXTENSIONS

def validate_file_size(file_size: int) -> bool:
    return file_size <= settings.MAX_UPLOAD_SIZE
