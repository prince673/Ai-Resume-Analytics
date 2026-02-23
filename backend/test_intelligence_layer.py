import requests
import json

URL = "http://127.0.0.1:8000/api/reports/generate"

# Sample Input (Simulating Pipeline Output)
SAMPLE_DATA = {
    "profile": {
        "name": "Jane Doe",
        "email": "jane@example.com",
        "location": "San Francisco",
        "organizations": ["Tech Corp", "Startup Inc"]
    },
    "skills": ["Python", "FastAPI", "React", "Docker", "AWS", "Machine Learning"],
    "layout_analysis": ["Missing Summary", "Format Warning: Tables detected"],
    "scores": {
        "skill_score": 85,
        "layout_score": 70,
        "ats_score": 78
    },
    "raw_text": "Experienced Software Engineer with a focus on backend systems... (short text)" 
}

def test_intelligence_layer():
    print(f"Sending request to {URL}...")
    try:
        response = requests.post(URL, json=SAMPLE_DATA)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("\n--- ATS REPORT ---")
            print(json.dumps(data["ats_report"], indent=2))
            
            print("\n--- IMPROVEMENTS ---")
            print(json.dumps(data["improvement_suggestions"], indent=2))
            
            print("\n--- CAREER RECOMMENDATIONS ---")
            print(json.dumps(data["career_recommendations"], indent=2))
        else:
            print("❌ Failed!")
            print(response.text)
            
    except Exception as e:
        print(f"Test Failed: {e}")

if __name__ == "__main__":
    test_intelligence_layer()
