import os
import fitz  # PyMuPDF
import docx
from fastapi import UploadFile, HTTPException
from app.core.config import settings
from app.core.logging_config import get_logger

logger = get_logger(__name__)

class FileService:
    @staticmethod
    async def save_upload(file: UploadFile) -> str:
        """Save uploaded file to disk and return the path."""
        try:
            file_path = os.path.join(settings.UPLOAD_DIR, file.filename)
            with open(file_path, "wb") as buffer:
                content = await file.read()
                buffer.write(content)
            return file_path
        except Exception as e:
            logger.error(f"Error saving file {file.filename}: {str(e)}")
            raise HTTPException(status_code=500, detail="Failed to save file")

    @staticmethod
    def extract_text(file_path: str) -> str:
        """Extract text from PDF or DOCX file."""
        ext = os.path.splitext(file_path)[1].lower()
        
        try:
            if ext == ".pdf":
                return FileService._extract_from_pdf(file_path)
            elif ext == ".docx":
                return FileService._extract_from_docx(file_path)
            else:
                raise ValueError(f"Unsupported file format: {ext}")
        except Exception as e:
            logger.error(f"Error extracting text from {file_path}: {str(e)}")
            raise HTTPException(status_code=500, detail="Failed to extract text from file")

    @staticmethod
    def _extract_from_pdf(file_path: str) -> str:
        text = ""
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        return text

    @staticmethod
    def _extract_from_docx(file_path: str) -> str:
        doc = docx.Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])
