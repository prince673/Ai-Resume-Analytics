from typing import Dict, List, Any
import torch
import time
from sentence_transformers import util
from app.core.model_loader import get_model_loader
from app.core.logging_config import get_logger
from app.utils.constants import SKILL_LIST

logger = get_logger(__name__)

class SkillService:
    # Cache encoded skills to avoid re-encoding on every request
    _encoded_skills = None
    
    @classmethod
    def _get_encoded_skills(cls, model):
        """Lazy load encoded skills."""
        if cls._encoded_skills is None:
            logger.info("Encoding skill database...")
            # Encode on the same device as the model
            cls._encoded_skills = model.encode(SKILL_LIST, convert_to_tensor=True)
        return cls._encoded_skills

    @staticmethod
    def extract_skills(text: str, threshold: float = 0.45) -> Dict[str, Any]:
        """
        Extract skills using semantic similarity.
        Compares resume chunks against predefined skill list.
        """
        start_time = time.time()
        
        response = {
            "matched_skills": [],
            "skill_score": 0,
            "inference_time": 0.0
        }
        
        if not text:
            return response

        try:
            loader = get_model_loader()
            model = loader.get_embedding_model()
            
            # Get pre-encoded skills
            skill_embeddings = SkillService._get_encoded_skills(model)
            
            # Chunking the resume text
            # Sentence transformers work best on sentences/short paragraphs.
            # Splitting by newline is a decent heuristic for resumes.
            chunks = [c.strip() for c in text.split('\n') if len(c.strip()) > 5]
            
            if not chunks:
                return response
                
            # Encode resume chunks
            # limit checks to avoid OOM or timeout on huge docs
            chunks = chunks[:150] 
            
            with torch.no_grad():
                resume_embeddings = model.encode(chunks, convert_to_tensor=True)
                
            # Compute Cosine Similarity
            # Matrix: (NumSkills) x (NumChunks)
            cosine_scores = util.cos_sim(skill_embeddings, resume_embeddings)
            
            # Find max score for each skill across all chunks
            # dim=1 means max across chunks
            max_scores_per_skill, _ = torch.max(cosine_scores, dim=1)
            
            matched_indices = torch.where(max_scores_per_skill > threshold)[0]
            
            matched_skills = []
            for idx in matched_indices:
                matched_skills.append(SKILL_LIST[idx.item()])
            
            # Exact match fallback (catch keywords that embedding might miss or be ambiguous about)
            # This is "hybrid" search
            text_lower = text.lower()
            for skill in SKILL_LIST:
                if skill not in matched_skills and f" {skill.lower()} " in f" {text_lower} ":
                    # Check for whole word match with padding
                    matched_skills.append(skill)
            
            response["matched_skills"] = sorted(list(set(matched_skills)))
            
            # Simple scoring logic: 1 point per skill, max 100
            response["skill_score"] = min(100, len(response["matched_skills"]) * 2)
            
            response["inference_time"] = round(time.time() - start_time, 4)
            logger.info(f"Skill extraction finished in {response['inference_time']}s. Found {len(response['matched_skills'])} skills.")
            
            return response

        except Exception as e:
            logger.error(f"Error in Skill extraction: {str(e)}")
            return response
