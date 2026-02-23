from typing import List

class SuggestionService:
    @staticmethod
    def generate_suggestions(scores: dict, layout_issues: List[str], missing_skills: List[str] = None) -> List[str]:
        suggestions = []
        
        ats = scores.get("ats_score", 0)
        
        if ats < 50:
            suggestions.append("Critical: Your resume needs significant improvement to pass ATS systems.")
        elif ats < 75:
            suggestions.append("Improvement Needed: Your resume is okay but could be better optimized.")
        else:
            suggestions.append("Great Job: Your resume is well-optimized!")
            
        for issue in layout_issues:
            if "looks good" not in issue.lower():
                suggestions.append(f"Fix Layout: {issue}")
                
        # Generic suggestions
        suggestions.append("Ensure you use quantifiable metrics in your experience (e.g., 'Increased sales by 20%').")
        suggestions.append("Use active verbs (e.g., 'Led', 'Developed', 'Created') to start bullet points.")
        
        return suggestions
