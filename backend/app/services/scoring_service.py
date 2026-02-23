from typing import List, Dict

class ScoringService:
    @staticmethod
    def calculate_scores(skills: List[str], layout_issues: List[str]) -> Dict[str, float]:
        """Calculate ATS, Skill, and Layout scores."""
        
        # Skill Score
        # Assume 5 skills is "okay", 10+ is "good"
        skill_count = len(skills)
        skill_score = min(100.0, skill_count * 10.0) 
        
        # Layout Score
        # Start at 100, deduct for issues
        # Issues usually contain positive "Good" message if empty? logic check needed
        layout_deduction = 0
        if "layout structure looks good" in str(layout_issues[0]).lower():
             layout_deduction = 0
        else:
            layout_deduction = len(layout_issues) * 15
            
        layout_score = max(0.0, 100.0 - layout_deduction)
        
        # ATS Score
        # Weighted average
        ats_score = (skill_score * 0.6) + (layout_score * 0.4)
        
        return {
            "ats_score": round(ats_score, 1),
            "skill_score": round(skill_score, 1),
            "layout_score": round(layout_score, 1)
        }
