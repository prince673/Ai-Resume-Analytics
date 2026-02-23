from typing import Dict, List, Any
from app.utils.scoring_rules import (
    GRADE_THRESHOLDS, 
    MIN_SKILL_SCORE, 
    MIN_LAYOUT_SCORE,
    STRENGTH_MESSAGES, 
    WEAKNESS_MESSAGES
)

class AnalysisService:
    @staticmethod
    def generate_ats_report(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a comprehensive ATS report with grade, strengths, and weaknesses.
        """
        scores = data.get("scores", {})
        ats_score = scores.get("ats_score", 0)
        skill_score = scores.get("skill_score", 0)
        layout_score = scores.get("layout_score", 0)
        profile = data.get("profile", {})
        
        # 1. Calculate Grade
        grade = "F"
        for g, threshold in GRADE_THRESHOLDS.items():
            if ats_score >= threshold:
                grade = g
                break
                
        # 2. Identify Strengths
        strengths = []
        if skill_score >= MIN_SKILL_SCORE:
            strengths.append(STRENGTH_MESSAGES["high_skill"])
        if layout_score >= MIN_LAYOUT_SCORE:
            strengths.append(STRENGTH_MESSAGES["good_layout"])
        if profile.get("email") and profile.get("phone"):
            strengths.append(STRENGTH_MESSAGES["contact_info"])
            
        # 3. Identify Weaknesses
        weaknesses = []
        if skill_score < MIN_SKILL_SCORE:
            weaknesses.append(WEAKNESS_MESSAGES["low_skill"])
        if layout_score < MIN_LAYOUT_SCORE:
            weaknesses.append(WEAKNESS_MESSAGES["bad_layout"])
        if not profile.get("email") or not profile.get("phone"):
            weaknesses.append(WEAKNESS_MESSAGES["missing_contact"])
            
        # Check for missing sections in layout analysis
        layout_analysis = data.get("layout_analysis", {})
        if isinstance(layout_analysis, list):
             # Simple heuristic if layout_analysis is a list of strings
             for issue in layout_analysis:
                 if "missing" in issue.lower():
                     weaknesses.append(issue)
        elif isinstance(layout_analysis, dict):
            missing = layout_analysis.get("missing_sections", [])
            if missing:
                weaknesses.append(f"{WEAKNESS_MESSAGES['missing_sections']} ({', '.join(missing)})")

        return {
            "overall_score": ats_score,
            "grade": grade,
            "strengths": strengths,
            "weaknesses": weaknesses
        }
