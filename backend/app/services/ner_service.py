from typing import Dict, List, Any
import torch
import time
from app.core.model_loader import get_model_loader
from app.core.logging_config import get_logger

logger = get_logger(__name__)

class NERService:
    @staticmethod
    def extract_entities(text: str) -> Dict[str, Any]:
        """
        Extract named entities using BERT NER.
        Returns structured JSON with names, orgs, locations.
        """
        start_time = time.time()
        
        # Default response structure
        response = {
            "name": None,
            "organizations": [],
            "locations": [],
            "misc": [],
            "inference_time": 0.0
        }

        if not text:
            return response

        try:
            loader = get_model_loader()
            ner_pipeline = loader.get_ner_model()
            
            # Truncate text to avoid token limit issues (simple approach for MVP)
            # BERT max tokens is 512. Pipeline handles splitting but can be slow on CPU if text is huge.
            # Limiting to first ~2000 chars covers most resume headers/summaries where entities are found.
            processed_text = text[:2500] 
            
            # Inference with no_grad for efficiency
            with torch.no_grad():
                results = ner_pipeline(processed_text)
            
            # Process results (aggregation_strategy="simple" groups subwords)
            for entity in results:
                group = entity.get("entity_group")
                word = entity.get("word", "").strip()
                score = entity.get("score")
                
                # Filter low confidence
                if score < 0.4:
                    continue
                
                if group == "PER":
                    # Simple logic: First found person is likely the candidate
                    if not response["name"]:
                        response["name"] = word
                elif group == "ORG":
                    if word not in response["organizations"]:
                        response["organizations"].append(word)
                elif group == "LOC":
                    if word not in response["locations"]:
                        response["locations"].append(word)
                elif group == "MISC":
                    if word not in response["misc"]:
                        response["misc"].append(word)
                        
            response["inference_time"] = round(time.time() - start_time, 4)
            logger.info(f"NER extraction finished in {response['inference_time']}s")
            
            return response

        except Exception as e:
            logger.error(f"Error in NER extraction: {str(e)}")
            # Return empty structure on failure
            return response
