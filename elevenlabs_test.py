
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not API_KEY:
    raise ValueError("ElevenLabs API key not found!")

VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"

url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

headers = {
    "xi-api-key": API_KEY,
    "Content-Type": "application/json"
}

data = {
    "text": "Hello! I am your personal AI assistant. How can I help you today?",
    "model_id": "eleven_multilingual_v2"
}

print("Generating speech...")

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=120
)

if response.status_code == 200:
    with open("assistant_response.mp3", "wb") as file:
        file.write(response.content)

    print("Speech generated successfully!")
    print("Saved as assistant_response.mp3")
else:
    print("Error:", response.status_code)
    print(response.text)
