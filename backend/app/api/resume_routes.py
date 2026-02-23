from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Resume
from app.schemas.resume_schema import ResumeResponse
from app.services.file_service import FileService
from app.services.ner_service import NERService
from app.services.skill_service import SkillService
from app.services.layout_service import LayoutService
from app.services.scoring_service import ScoringService
from app.services.suggestion_service import SuggestionService
from app.core.logging_config import get_logger
import asyncio
from concurrent.futures import ThreadPoolExecutor
import time
import re
from fastapi.responses import FileResponse 
from app.services.report_service import ReportService 
from app.services.analysis_service import AnalysisService
from app.services.improvement_service import ImprovementService
from app.services.career_service import CareerService

logger = get_logger(__name__)
router = APIRouter()

def extract_contact_info(text: str):
    """Fallback regex for email and phone since BERT NER doesn't do it well."""
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'(\+\d{1,2}\s?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}'
    
    email = re.search(email_pattern, text)
    phone = re.search(phone_pattern, text)
    
    return {
        "email": email.group(0) if email else None,
        "phone": phone.group(0) if phone else None
    }

@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload resume, extract text, run parallel AI pipelines, 
    calculate scores, and return structured analysis.
    """
    start_time = time.time()
    
    # 1. Save File and Extract Text
    try:
        file_path = await FileService.save_upload(file)
        text = FileService.extract_text(file_path)
    except Exception as e:
        logger.error(f"File processing failed: {e}")
        raise HTTPException(status_code=400, detail=str(e))
        
    # 2. Parallel Processing
    loop = asyncio.get_event_loop()
    with ThreadPoolExecutor() as pool:
        ner_task = loop.run_in_executor(pool, NERService.extract_entities, text)
        skill_task = loop.run_in_executor(pool, SkillService.extract_skills, text)
        layout_task = loop.run_in_executor(pool, LayoutService.analyze_layout, text)
        
        # Wait for all
        ner_result, skill_result, layout_issues = await asyncio.gather(ner_task, skill_task, layout_task)
    
    # 3. Process Model Results
    # Consolidate NER with regex fallback
    contact_info = extract_contact_info(text)
    
    # Handle NER structure {"name": ..., "organizations": ..., "locations": ...}
    candidate_name = ner_result.get("name")
    
    # locations is a list, take first or join
    locations = ner_result.get("locations", [])
    location_str = locations[0] if locations else None
    
    # Skills structure {"matched_skills": [], ...}
    extracted_skills = skill_result.get("matched_skills", [])
    
    # 4. Calculate Scores
    scores = ScoringService.calculate_scores(extracted_skills, layout_issues)
    
    profile_data = {
        "name": candidate_name,
        "email": contact_info["email"],
        "phone": contact_info["phone"],
        "location": location_str,
        "organizations": ner_result.get("organizations", [])
    }
    
    # 5. Intelligence Layer (New)
    pipeline_data = {
        "profile": profile_data,
        "skills": extracted_skills,
        "layout_analysis": layout_issues,
        "scores": scores,
        "raw_text": text
    }
    
    ats_report = AnalysisService.generate_ats_report(pipeline_data)
    improvements = ImprovementService.generate_improvements(pipeline_data)
    career_recs = CareerService.generate_career_suggestions(pipeline_data)
    
    # 6. Save to DB
    # We save specific fields to existing columns, and JSON blobs for the rest
    db_resume = Resume(
        filename=file.filename,
        file_path=file_path,
        extracted_text=text,
        candidate_name=profile_data.get("name"),
        email=profile_data.get("email"),
        location=profile_data.get("location"),
        phone=profile_data.get("phone"),
        skills_json=extracted_skills,
        entities_json=ner_result, 
        layout_analysis_json=layout_issues,
        suggestions_json=improvements, # Saving new improvements here 
        ats_score=scores["ats_score"],
        skill_score=scores["skill_score"],
        layout_score=scores["layout_score"]
    )
    
    db.add(db_resume)
    db.commit()
    db.refresh(db_resume)
    
    processing_time = (time.time() - start_time) * 1000
    
    # Return enriched response
    # Note: frontend needs to handle these new fields
    return {
        "resume_id": db_resume.id,
        "profile": profile_data,
        "skills": extracted_skills,
        "layout_analysis": layout_issues,
        "scores": scores,
        "suggestions": improvements,
        "ats_report": ats_report,
        "career_recommendations": career_recs,
        "processing_time_ms": processing_time,
        "created_at": db_resume.created_at
    }

@router.get("/export/csv") 
def export_csv(db: Session = Depends(get_db)): 
    resumes = db.query(Resume).all() 
    data = [] 
    for r in resumes: 
        data.append({ 
            "id": r.id, 
            "name": r.candidate_name, 
            "email": r.email, 
            "ats_score": r.ats_score, 
            "date": r.created_at 
        }) 
     
    csv_content = ReportService.generate_csv_report(data) 
    
    file_path = "resumes_export.csv" 
    with open(file_path, "w") as f: 
        f.write(csv_content) 
         
    return FileResponse(file_path, media_type="text/csv", filename="resumes_report.csv") 
