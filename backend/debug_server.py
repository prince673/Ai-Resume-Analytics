import requests
import json

def check_server():
    base_url = "http://127.0.0.1:8000"
    print(f"Checking server at {base_url}...")
    
    # 1. Check Root
    try:
        r = requests.get(base_url)
        print(f"GET / status: {r.status_code}")
        print(f"GET / content: {r.text[:100]}...")
    except Exception as e:
        print(f"GET / failed: {e}")

    # 2. Check Docs
    try:
        r = requests.get(f"{base_url}/docs")
        print(f"GET /docs status: {r.status_code}")
    except Exception as e:
        print(f"GET /docs failed: {e}")

    # 3. Check OpenAPI
    try:
        r = requests.get(f"{base_url}/openapi.json")
        print(f"GET /openapi.json status: {r.status_code}")
        if r.status_code == 200:
            data = r.json()
            paths = list(data.get("paths", {}).keys())
            print(f"Registered Paths: {paths}")
        else:
            print(f"OpenAPI content: {r.text[:200]}")
    except Exception as e:
        print(f"GET /openapi.json failed: {e}")

if __name__ == "__main__":
    check_server()
