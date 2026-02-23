from typing import Dict, Any, List
from app.utils.career_map import ROLE_SKILL_CLUSTERS, LEARNING_PATHS

class CareerService:
    @staticmethod
    def generate_career_suggestions(data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Match candidate skills to potential job roles and suggest learning paths.
        """
        candidate_skills = [s.lower() for s in data.get("skills", [])]
        
        # If no skills detected, trying to infer from experience or summary could be an advanced step.
        # For now, we provide a generic "Starter" path.
        if not candidate_skills:
            return CareerService._get_general_fallback("No specific technical skills detected. Focus on building a strong foundation.")

        # 1. Find Best Matching Roles
        role_matches = []
        
        for role, required_skills in ROLE_SKILL_CLUSTERS.items():
            # semantic/keyword matching
            matched_skills = [req for req in required_skills if any(req in skill for skill in candidate_skills)]
            missing_skills = [req for req in required_skills if req not in matched_skills]
            
            match_count = len(matched_skills)
            total_required = len(required_skills)
            
            # Avoid division by zero
            if total_required == 0:
                continue
                
            match_percentage = (match_count / total_required) * 100
            
            if match_count > 0:
                role_matches.append({
                    "role": role,
                    "match": match_percentage,
                    "match_count": match_count,
                    "matched_skills": matched_skills,
                    "missing_skills": missing_skills
                })
                
        # Sort by match percentage DESC, then by match_count DESC
        role_matches.sort(key=lambda x: (x["match"], x["match_count"]), reverse=True)
        
        top_roles = []
        
        # Strategy 1: High Confidence Matches (> 20%)
        high_confidence_matches = [r for r in role_matches if r["match"] > 20]
        
        if high_confidence_matches:
            top_roles = high_confidence_matches[:3]
        else:
            # Strategy 2: Best Effort (Highest raw count)
            # If no good percentage match, maybe they have 3 skills for "Full Stack" but "Full Stack" has 20 required skills (15%). 
            # It's still better than nothing.
            if role_matches:
                 top_roles = role_matches[:3]
        
        if not top_roles:
            return CareerService._get_general_fallback("Skills detected but no specific role alignment found.")
            
        # 2. Generate Learning Path for the Top Role
        primary_role = top_roles[0]["role"]
        learning_info = LEARNING_PATHS.get(primary_role, {})
        
        # Ensure we have a valid structure even if dictionary lookup fails
        if not learning_info:
             return CareerService._get_general_fallback(f"Learning path data missing for {primary_role}.")

        return {
            "recommended_roles": [r["role"] for r in top_roles],
            "skill_gaps": top_roles[0]["missing_skills"],
            "learning_path": {
                "role": primary_role,
                "skills_to_learn": learning_info.get("skills_to_learn", []),
                "project_idea": learning_info.get("project_idea", "Build a portfolio project demonstrating your core skills."),
                "certification": learning_info.get("certification", "Relevant Professional Certification")
            }
        }

    @staticmethod
    def _get_general_fallback(reason: str) -> Dict[str, Any]:
        """Provides a generic software engineering path when no specific match is found."""
        return {
            "recommended_roles": ["General Software Engineering"],
            "skill_gaps": ["Core Computer Science Concepts", "Problem Solving", "Basic Programming"],
            "learning_path": {
                "role": "Software Engineering Vendor",
                "skills_to_learn": ["Git/GitHub", "Basic Python/JS", "Data Structures", "Algorithms"],
                "project_idea": "Build a personal portfolio website to showcase your projects.",
                "certification": "CS50: Introduction to Computer Science"
            }
        }
