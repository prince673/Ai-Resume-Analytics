from typing import Dict, Any, List

class ImprovementService:
    @staticmethod
    def generate_improvements(data: Dict[str, Any]) -> List[str]:
        """
        Generate actionable improvement suggestions based on resume analysis.
        """
        suggestions = []
        
        scores = data.get("scores", {})
        skill_score = scores.get("skill_score", 0)
        layout_score = scores.get("layout_score", 0)
        
        # 1. Content Suggestions
        raw_text = data.get("raw_text", "")
        word_count = len(raw_text.split()) if raw_text else 0
        
        if word_count < 200:
            suggestions.append("Resume is too short. Expand your experience descriptions to provide more context.")
        elif word_count > 1000:
            suggestions.append("Resume might be too long. Try to condense it to 1-2 pages.")
            
        if "summary" not in raw_text.lower()[:500]: # Heuristic check
            suggestions.append("Consider adding a Professional Summary at the top to highlight your key qualifications.")
            
        # 2. Skill Suggestions
        if skill_score < 70:
            suggestions.append("Enrich your Skills section with more specific technical keywords relevant to your target role.")
            
        # 3. Impact Suggestions (Heuristic for numbers)
        if not any(char.isdigit() for char in raw_text):
            suggestions.append("Quantify your achievements! Use numbers and percentages to demonstrate impact (e.g., 'Increased sales by 20%').")
            
        # 4. Layout Suggestions
        layout_analysis = data.get("layout_analysis", [])
        if isinstance(layout_analysis, list):
            for issue in layout_analysis:
                if "fail" in issue.lower() or "warning" in issue.lower():
                    # Extract the core message if possible, or just use a generic one
                    suggestions.append(f"Fix layout issue: {issue}")
        
        # Default suggestion if list is empty
        if not suggestions:
            suggestions.append("Great job! Continue to tailor your resume for specific job applications.")
            
        return suggestions
