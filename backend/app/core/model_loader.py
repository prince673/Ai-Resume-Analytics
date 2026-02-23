import time
import torch
from threading import Lock
from transformers import pipeline
from sentence_transformers import SentenceTransformer
from app.core.config import settings
from app.core.logging_config import get_logger

logger = get_logger(__name__)

class ModelLoader:
    _instance = None
    _lock = Lock()
    
    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(ModelLoader, cls).__new__(cls)
                cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
            
        self.ner_pipeline = None
        self.embedding_model = None
        self.device = -1 # Default to CPU
        
        if settings.USE_GPU and torch.cuda.is_available():
            self.device = 0
            logger.info("GPU detected. Models will load on CUDA.")
        else:
            logger.info("Using CPU for model inference.")
            
        self._load_models()
        self._initialized = True
    
    def _load_models(self):
        """Load models into memory with error handling and timing."""
        try:
            # Load NER Model
            start_time = time.time()
            logger.info(f"Loading NER model: {settings.NER_MODEL_NAME}...")
            
            self.ner_pipeline = pipeline(
                "ner", 
                model=settings.NER_MODEL_NAME, 
                aggregation_strategy="simple",
                device=self.device
            )
            
            elapsed = time.time() - start_time
            logger.info(f"NER model loaded successfully in {elapsed:.2f}s")
            
            # Load Embedding Model
            start_time = time.time()
            logger.info(f"Loading Embedding model: {settings.EMBEDDING_MODEL_NAME}...")
            
            self.embedding_model = SentenceTransformer(
                settings.EMBEDDING_MODEL_NAME,
                device="cuda" if self.device == 0 else "cpu"
            )
            
            elapsed = time.time() - start_time
            logger.info(f"Embedding model loaded successfully in {elapsed:.2f}s")
            
        except Exception as e:
            logger.critical(f"Failed to load models: {str(e)}")
            raise e

    def get_ner_model(self):
        if not self.ner_pipeline:
            raise RuntimeError("NER model not initialized")
        return self.ner_pipeline

    def get_embedding_model(self):
        if not self.embedding_model:
            raise RuntimeError("Embedding model not initialized")
        return self.embedding_model

# Global instance managed by singleton pattern
# model_loader = ModelLoader() # Removed eager instantiation

def get_model_loader():
    return ModelLoader()
