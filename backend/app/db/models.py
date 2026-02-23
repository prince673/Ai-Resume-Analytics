from sqlalchemy import Column, Integer, String, Float, JSON, DateTime, Text
from sqlalchemy.sql import func
from app.db.base import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True, index=True)
    
    # Candidate Info
    candidate_name = Column(String, nullable=True)
    email = Column(String, nullable=True)
    phone = Column(String, nullable=True)
    location = Column(String, nullable=True)
    
    # Analysis Data
    skills_json = Column(JSON, default=list)  # List of extracted skills
    entities_json = Column(JSON, default=list) # List of extracted NER entities
    layout_analysis_json = Column(JSON, default=list) # Layout issues found
    suggestions_json = Column(JSON, default=list) # Improvement suggestions
    
    # Scores
    ats_score = Column(Float, default=0.0)
    skill_score = Column(Float, default=0.0)
    layout_score = Column(Float, default=0.0)
    
    # Metadata
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    extracted_text = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
