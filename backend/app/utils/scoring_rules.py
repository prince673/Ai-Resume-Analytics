# Scoring and Grading Constants

GRADE_THRESHOLDS = {
    "A": 90,
    "B": 75,
    "C": 60,
    "D": 40,
    "F": 0
}

WEIGHTS = {
    "skill_score": 0.5,
    "layout_score": 0.3,
    "ats_format_score": 0.2
}

# Thresholds for specific checks
MIN_SKILL_SCORE = 70
MIN_LAYOUT_SCORE = 80
RESUME_LENGTH_THRESHOLD = 200 # Words

# Strength/Weakness Messages
STRENGTH_MESSAGES = {
    "high_skill": "Strong technical skill presence detected.",
    "good_layout": "Resume layout is well-optimized for ATS parsing.",
    "contact_info": "Contact information is complete and easy to find.",
    "strong_keywords": "Good usage of industry-standard keywords."
}

WEAKNESS_MESSAGES = {
    "low_skill": "Skill section could be more comprehensive.",
    "bad_layout": "Layout issues detected that may confuse ATS parsers.",
    "missing_contact": "Critical contact information is missing.",
    "short_content": "Resume content is too brief for a thorough evaluation.",
    "missing_sections": "Key resume sections (e.g., Experience, Education) appear to be missing."
}
