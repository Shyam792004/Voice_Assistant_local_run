
import os
import requests
import soundfile as sf
from dotenv import load_dotenv
from transformers import pipeline

# Load API key
load_dotenv()
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

# Configuration
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2:1b"
VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"

# Load Whisper
print("Loading Whisper...")
whisper = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny",
    device=-1
)

def listen():
    print("\nReading your voice...")
    audio, sample_rate = sf.read("sample.wav")

    result = whisper({
        "raw": audio,
        "sampling_rate": sample_rate
    })

    return result["text"]


def think(text):
    print("\nAI is thinking...")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": OLLAMA_MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a friendly personal AI voice assistant. Give simple and helpful answers."
                },
                {
                    "role": "user",
                    "content": text
                }
            ],
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["message"]["content"]


def speak(text):
    print("\nGenerating voice...")

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    response = requests.post(
        url,
        headers={
            "xi-api-key": ELEVENLABS_API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "text": text,
            "model_id": "eleven_multilingual_v2"
        },
        timeout=120
    )

    response.raise_for_status()

    with open("assistant_response.mp3", "wb") as file:
        file.write(response.content)

    print("Audio saved as assistant_response.mp3")


# Main workflow
if __name__ == "__main__":

    if not ELEVENLABS_API_KEY:
        raise ValueError("ElevenLabs API key missing!")

    user_text = listen()
    print("\nYou said:", user_text)

    ai_response = think(user_text)
    print("\nAssistant:", ai_response)

    speak(ai_response)

    print("\nYour Personal AI Assistant completed its task!")
