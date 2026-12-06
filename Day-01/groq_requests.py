import os
import requests
from dotenv import load_dotenv

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Groq API endpoint
url = "https://api.groq.com/openai/v1/chat/completions"

# Request headers
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

# Request data
data = {
    "model": "openai/gpt-oss-120b",
    "messages": [
        {
            "role": "user",
            "content": "Hello! Introduce yourself."
        }
    ]
}

# Send API request
response = requests.post(
    url,
    headers=headers,
    json=data
)

# Display response
print("Status Code:", response.status_code)

if response.status_code == 200:
    result = response.json()
    print("AI Response:", result["choices"][0]["message"]["content"])
else:
    print("Error:", response.text)