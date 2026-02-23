from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging_config import setup_logging
from app.core.model_loader import get_model_loader
from app.db.base import Base
from app.db.session import engine
from app.api.resume_routes import router as resume_router
from app.api.report_routes import router as report_router
import contextlib

@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    setup_logging()
    
    # Trigger model loading explicitly on startup
    get_model_loader()
    
    # Create DB tables
    Base.metadata.create_all(bind=engine)
    
    yield
    # Shutdown logic if needed

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume_router, prefix="/api/resumes", tags=["resumes"])
app.include_router(report_router, prefix="/api/reports", tags=["reports"])


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
