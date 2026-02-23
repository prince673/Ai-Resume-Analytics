from typing import List, Dict, Any
from app.core.logging_config import get_logger

logger = get_logger(__name__)

class LayoutService:
    @staticmethod
    def analyze_layout(text: str) -> List[str]:
        """Rule-based layout analysis."""
        issues = []
        
        if not text:
            return ["Empty document"]
            
        # 1. Check Length
        word_count = len(text.split())
        if word_count < 100:
            issues.append("Resume is too short (under 100 words).")
        if word_count > 2000:
            issues.append("Resume might be too long (> 2000 words).")
            
        # 2. Check for Sections (Rule-based keywords)
        text_lower = text.lower()
        required_sections = ["education", "experience", "skills", "projects"]
        missing_sections = [sec for sec in required_sections if sec not in text_lower]
        
        if missing_sections:
            for sec in missing_sections:
                issues.append(f"Missing section: {sec.capitalize()}")
        
        # 3. Check for specific formatting indicators (Naive)
        # E.g. bullet points usually come in as specific chars depending on extraction
        # We can check for a lack of structure if we see huge blocks of text? 
        # Hard with raw text. 
        
        if not issues:
            issues.append("Layout structure looks good based on text analysis.")
            
        return issues
