from pydantic import BaseModel
from typing import List, Dict, Any, Optional

# --- Input Schemas (Matches Pipeline Output) ---

class ProfileInput(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    location: Optional[str] = None
    organizations: Optional[List[str]] = []

class LayoutAnalysisInput(BaseModel):
    missing_sections: Optional[List[str]] = []
    format_issues: Optional[List[str]] = []

class ScoresInput(BaseModel):
    skill_score: float
    layout_score: float
    ats_score: float

class PipelineOutput(BaseModel):
    profile: ProfileInput
    skills: List[str]
    layout_analysis: Any # Can be list of strings or dict, handled flexibly
    scores: ScoresInput
    raw_text: Optional[str] = "" 

# --- Output Schemas (Report) ---

class AtsReport(BaseModel):
    overall_score: float
    grade: str
    strengths: List[str]
    weaknesses: List[str]

class LearningPath(BaseModel):
    role: str
    skills_to_learn: List[str]
    project_idea: str
    certification: str

class CareerRecommendations(BaseModel):
    recommended_roles: List[str]
    skill_gaps: List[str]
    learning_path: Optional[LearningPath] = None

class FullReportResponse(BaseModel):
    ats_report: AtsReport
    improvement_suggestions: List[str]
    career_recommendations: CareerRecommendations
