from fastapi import APIRouter, HTTPException
from app.schemas.report_schema import PipelineOutput, FullReportResponse
from app.services.analysis_service import AnalysisService
from app.services.improvement_service import ImprovementService
from app.services.career_service import CareerService
from app.core.logging_config import get_logger

logger = get_logger(__name__)
router = APIRouter()

@router.post("/generate", response_model=FullReportResponse)
async def generate_report(data: PipelineOutput):
    """
    Generate a full Post-Processing Intelligence Report 
    based on the extraction pipeline output.
    """
    try:
        # Convert Pydantic model to dict for services
        input_data = data.model_dump()
        
        # 1. ATS Analysis
        ats_report = AnalysisService.generate_ats_report(input_data)
        
        # 2. Improvements
        suggestions = ImprovementService.generate_improvements(input_data)
        
        # 3. Career Recommendations
        career_rec = CareerService.generate_career_suggestions(input_data)
        
        return {
            "ats_report": ats_report,
            "improvement_suggestions": suggestions,
            "career_recommendations": career_rec
        }
        
    except Exception as e:
        logger.error(f"Report generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"Report generation failed: {str(e)}")
