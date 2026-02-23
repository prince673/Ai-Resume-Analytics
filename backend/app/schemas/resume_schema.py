from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class Profile(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = None

class Scores(BaseModel):
    ats_score: float
    skill_score: float
    layout_score: float

from app.schemas.report_schema import AtsReport, CareerRecommendations

class ResumeResponse(BaseModel):
    resume_id: int
    profile: Profile
    skills: List[str]
    layout_analysis: List[str]
    scores: Scores
    suggestions: List[str]
    ats_report: AtsReport
    career_recommendations: CareerRecommendations
    processing_time_ms: float
    created_at: datetime

    class Config:
        from_attributes = True
