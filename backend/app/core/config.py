import os
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Resume Analytics System"
    API_V1_STR: str = "/api"
    
    # Project Paths
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    UPLOAD_DIR: str = os.path.join(BASE_DIR, "uploads")
    DATABASE_URL: str = f"sqlite:///{os.path.join(BASE_DIR, 'resume.db')}"
    
    # Security
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".docx", ".jpg", ".jpeg", ".png"]
    MAX_FILE_SIZE_MB: int = 10
    
    # Model Configuration
    NER_MODEL_NAME: str = "dslim/bert-base-NER"
    EMBEDDING_MODEL_NAME: str = "sentence-transformers/all-MiniLM-L6-v2"
    USE_GPU: bool = False 
    
    class Config:
        case_sensitive = True

settings = Settings()

# Ensure upload directory exists
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
