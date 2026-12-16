
import soundfile as sf
import requests
from transformers import pipeline

# STEP 1: Load Whisper
print("Loading Whisper Tiny...")

whisper = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny",
    device=-1
)

# STEP 2: Read audio
print("Reading audio...")

audio, sample_rate = sf.read("sample.wav")

# STEP 3: Convert speech into text
result = whisper({
    "raw": audio,
    "sampling_rate": sample_rate
})

transcribed_text = result["text"]

print("\nTranscribed Text:")
print(transcribed_text)

# STEP 4: Send text to Ollama
print("\nSending transcription to Ollama...")

response = requests.post(
    "http://localhost:11434/api/chat",
    json={
        "model": "llama3.2:1b",
        "messages": [
            {
                "role": "system",
                "content": "You are a friendly personal AI voice assistant. Give simple and helpful answers."
            },
            {
                "role": "user",
                "content": transcribed_text
            }
        ],
        "stream": False
    },
    timeout=120
)

response.raise_for_status()

ai_response = response.json()["message"]["content"]

print("\nAI Assistant:")
print(ai_response)
