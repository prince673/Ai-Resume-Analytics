import requests
import os
from reportlab.pdfgen import canvas

# Correct URL
URL = "http://127.0.0.1:8000/api/resumes/upload"
PDF_PATH = "test_resume.pdf"

def create_dummy_pdf():
    """Create a valid PDF file for testing."""
    c = canvas.Canvas(PDF_PATH)
    c.drawString(100, 750, "John Doe")
    c.drawString(100, 730, "Email: johndoe@example.com")
    c.drawString(100, 710, "Phone: 555-0199")
    c.drawString(100, 690, "Location: New York, NY")
    
    c.drawString(100, 650, "Experience:")
    c.drawString(100, 630, "- Senior Software Engineer at Google")
    c.drawString(100, 610, "- Built scalable APIs using Python and FastAPI")
    
    c.drawString(100, 570, "Skills:")
    c.drawString(100, 550, "Python, FastAPI, Docker, Kubernetes, AWS, Machine Learning")
    
    c.save()
    print(f"Created dummy PDF at {PDF_PATH}")

def run_test():
    # Force regeneration
    try:
        if os.path.exists(PDF_PATH):
            os.remove(PDF_PATH)
    except:
        pass
    create_dummy_pdf()
        
    print(f"Testing Upload to {URL}...")
    try:
        with open(PDF_PATH, "rb") as f:
            files = {"file": (PDF_PATH, f, "application/pdf")}
            response = requests.post(URL, files=files)
            
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print("✅ Success!")
                
                # Verify new fields
                if "ats_report" in data:
                    print(f"✅ ATS Report Found: Grade {data['ats_report'].get('grade')}")
                else:
                    print("❌ ATS Report MISSING")
                    
                if "career_recommendations" in data:
                    print(f"✅ Career Recs Found: {len(data['career_recommendations'].get('recommended_roles', []))} roles")
                else:
                    print("❌ Career Recs MISSING")
                    
                # print(data) # Commented out to reduce noise
            else:
                print("❌ Failed!")
                print(response.text)
                
    except Exception as e:
        print(f"Test Failed: {e}")

if __name__ == "__main__":
    run_test()
