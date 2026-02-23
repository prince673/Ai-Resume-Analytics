from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from fastapi.responses import StreamingResponse
from app.db.session import get_db
from app.db.models import Resume
from app.schemas.resume_schema import ResumeResponse
from app.services.report_service import ReportService
from typing import List

router = APIRouter()

@router.get("/resumes", response_model=List[ResumeResponse])
def get_all_resumes(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    """
    Get all processed resumes with pagination.
    """
    resumes = db.query(Resume).offset(skip).limit(limit).all()
    return resumes

@router.get("/resumes/{resume_id}", response_model=ResumeResponse)
def get_resume(resume_id: int, db: Session = Depends(get_db)):
    """
    Get detailed analysis of a specific resume.
    """
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
    return resume

@router.get("/export/csv")
def export_resumes_csv(db: Session = Depends(get_db)):
    """
    Export all resume data to CSV.
    """
    resumes = db.query(Resume).all()
    data = [
        {
            "ID": r.id,
            "Name": r.candidate_name,
            "Email": r.email,
            "Phone": r.phone,
            "ATS Score": r.ats_score,
            "Skill Score": r.skill_match_score,
            "Created At": r.created_at
        } 
        for r in resumes
    ]
    
    csv_file = ReportService.export_to_csv(data)
    
    return StreamingResponse(
        csv_file,
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=resumes_export.csv"}
    )

@router.get("/export/pdf/{resume_id}")
def export_resume_pdf(resume_id: int, db: Session = Depends(get_db)):
    """
    Export detailed analysis report for a specific resume in PDF.
    """
    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")
        
    resume_data = {
        "candidate_name": resume.candidate_name,
        "email": resume.email,
        "phone": resume.phone,
        "location": resume.location,
        "ats_score": resume.ats_score,
        "skill_match_score": resume.skill_match_score,
        "layout_score": resume.layout_score,
        "skills": resume.skills,
        "suggestions": resume.suggestions
    }
    
    pdf_file = ReportService.export_to_pdf(resume_data)
    
    return StreamingResponse(
        pdf_file,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=resume_{resume_id}_report.pdf"}
    )
