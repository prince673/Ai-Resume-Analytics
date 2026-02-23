import re
from typing import Dict, Optional

class EntityService:
    @staticmethod
    def extract_entities(text: str) -> Dict[str, Optional[str]]:
        """
        Extracts Name, Email, Phone, Location, and LinkedIn using regex and heuristics.
        """
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # 1. Name: First capitalized line with logical length
        name = None
        for line in lines[:20]:
            if line[0].isupper() and 3 < len(line) < 50:
                # Basic check to avoid headers like "CURRICULUM VITAE"
                if "resume" not in line.lower() and "cv" != line.lower():
                    name = line
                    break
        
        # 2. Email
        email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        email_match = re.search(email_regex, text)
        email = email_match.group(0) if email_match else None

        # 3. Phone
        phone_regex = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
        phone_match = re.search(phone_regex, text)
        phone = phone_match.group(0) if phone_match else None

        # 4. LinkedIn
        linkedin_regex = r'linkedin\.com/in/[a-zA-Z0-9_-]+'
        linkedin_match = re.search(linkedin_regex, text)
        linkedin = linkedin_match.group(0) if linkedin_match else None

        # 5. Location (Simple Heuristic: Look for City, State zip patterns or keywords)
        # This is very hard without NLP, using a placeholder/simple check
        location = None
        # Example: "New York, NY"
        loc_regex = r'([A-Z][a-z]+(?: [A-Z][a-z]+)*),? ([A-Z]{2})'
        loc_match = re.search(loc_regex, text)
        if loc_match:
            location = loc_match.group(0)

        return {
            "candidate_name": name,
            "email": email,
            "phone": phone,
            "linkedin": linkedin,
            "location": location
        }
