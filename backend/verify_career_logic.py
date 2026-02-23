import sys
import os

# Add the backend directory to sys.path so we can import app modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.career_service import CareerService
import json

def test_scenario(name, skills):
    print(f"\n--- Testing Scenario: {name} ---")
    data = {"skills": skills}
    result = CareerService.generate_career_suggestions(data)
    print(json.dumps(result, indent=2))
    
    # Basic assertions
    if not result.get("learning_path"):
        print("FAILED: learning_path is None (should be a fallback object)")
    else:
        print(f"Role Suggested: {result['learning_path'].get('role')}")

def main():
    # 1. Strong Match (Data Science)
    test_scenario("Strong Data Scientist", ["Python", "Machine Learning", "Pandas", "SQL", "Statistics"])

    # 2. New Role Match (Mobile)
    test_scenario("Mobile Developer", ["Flutter", "Dart", "Android", "React Native"])

    # 3. New Role Match (Cybersecurity)
    test_scenario("Cybersecurity", ["Network Security", "Penetration Testing", "Linux", "Firewalls"])

    # 4. Weak/Partial Match (Frontend but only React)
    test_scenario("Weak Frontend", ["React", "HTML"])

    # 5. Fallback (No Skills)
    test_scenario("Empty Skills", [])

    # 6. Fallback (Irrelevant Skills)
    test_scenario("Irrelevant Skills", ["Cooking", "Swimming"]) # Should likely hit fallback or very weak match if any keyword accidentally matches

if __name__ == "__main__":
    main()
