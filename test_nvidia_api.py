import os
import requests
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key from environment variables
api_key = os.getenv("NVIDIA_API_KEY")
if not api_key:
    print("Error: NVIDIA_API_KEY not found in environment variables")
    exit(1)

# API endpoints
BASE_URL = "https://inference.api.nvidia.com"
MODELS_ENDPOINT = "/v1/models"

# Headers
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# Get available models
def get_models():
    response = requests.get(f"{BASE_URL}{MODELS_ENDPOINT}", headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None

# Test a specific model (Kimi K2.5)
def test_kimi():
    data = {
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Tell me about the Kimi K2.5 model in one sentence."}
        ],
        "temperature": 0.7,
        "top_p": 0.95,
        "max_tokens": 100
    }
    
    response = requests.post(
        f"{BASE_URL}{MODELS_ENDPOINT}/moonshot/kimi-v2-5/chat/completions", 
        headers=headers,
        data=json.dumps(data)
    )
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None

if __name__ == "__main__":
    print("Testing NVIDIA API connection...")
    
    # Get models
    print("\n1. Fetching available models:")
    models = get_models()
    if models:
        print("Success! Available models:")
        for model in models.get("data", []):
            print(f"- {model.get('id')}")
    
    # Test Kimi
    print("\n2. Testing Kimi K2.5:")
    kimi_response = test_kimi()
    if kimi_response:
        print("Success! Response from Kimi K2.5:")
        print(kimi_response.get("choices", [{}])[0].get("message", {}).get("content", "No response"))
    
    print("\nAll tests complete.")
