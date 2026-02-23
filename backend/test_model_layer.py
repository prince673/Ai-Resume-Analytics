import requests
import json

def test_model_layer():
    url = "http://localhost:8000/test-model"
    
    # Test Payload
    payload = {
        "text": """
        Jane Doe is a Senior Data Scientist at Microsoft based in Seattle, WA.
        She has extensive experience with Python, PyTorch, and Azure Machine Learning.
        Previously, she worked at Amazon as a Machine Learning Engineer.
        She is also proficient in SQL, Docker, and Kubernetes.
        """
    }
    
    print(f"Sending request to {url}...")
    try:
        response = requests.post(url, json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print("\n✅ Success! Model Inference Result:")
            print(json.dumps(data, indent=2))
        else:
            print(f"\n❌ Failed! Status Code: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Make sure the backend is running: `uvicorn app.main:app --reload`")

if __name__ == "__main__":
    test_model_layer()
