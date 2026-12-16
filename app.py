
import streamlit as st
import soundfile as sf
import numpy as np
import requests
import os

from dotenv import load_dotenv
from transformers import pipeline


# ----------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Personal AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Personal AI Voice Assistant")

st.write(
    "Your AI assistant powered by "
    "Whisper, Ollama and ElevenLabs."
)

st.divider()


# ----------------------------------
# 2. LOAD ENVIRONMENT VARIABLES
# ----------------------------------

load_dotenv()

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"


# ----------------------------------
# 3. LOAD WHISPER MODEL
# ----------------------------------

@st.cache_resource
def load_whisper():

    return pipeline(
        "automatic-speech-recognition",
        model="openai/whisper-tiny",
        device=-1
    )


# ----------------------------------
# 4. OLLAMA AI RESPONSE
# ----------------------------------

def ask_ollama(prompt):

    url = "http://localhost:11434/api/chat"

    payload = {
        "model": "llama3.2:1b",

        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a friendly personal AI assistant. "
                    "Give clear, helpful and simple answers."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        "stream": False
    }

    response = requests.post(
        url,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


# ----------------------------------
# 5. ELEVENLABS TEXT TO SPEECH
# ----------------------------------

def generate_voice(text):

    if not ELEVENLABS_API_KEY:
        raise ValueError(
            "ELEVENLABS_API_KEY is missing from your .env file."
        )

    url = (
        f"https://api.elevenlabs.io/v1/text-to-speech/"
        f"{VOICE_ID}"
    )

    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    response = requests.post(
        url,
        json=payload,
        headers=headers,
        timeout=120
    )

    response.raise_for_status()

    audio_path = "assistant_response.mp3"

    with open(audio_path, "wb") as audio_file:
        audio_file.write(response.content)

    return audio_path


# ----------------------------------
# 6. MICROPHONE INPUT
# ----------------------------------

st.subheader("🎤 Talk to your assistant")

audio_file = st.audio_input("Record your voice")


# ----------------------------------
# 7. PROCESS THE VOICE
# ----------------------------------

if audio_file:

    st.audio(audio_file)

    if st.button("🚀 Ask Assistant", type="primary"):

        try:

            # STEP 1: SPEECH TO TEXT

            with st.spinner("🎧 Whisper is processing your voice..."):

                audio_data, sample_rate = sf.read(audio_file)

                if audio_data.ndim > 1:
                    audio_data = np.mean(audio_data, axis=1)

                result = load_whisper()({
                    "raw": audio_data,
                    "sampling_rate": sample_rate
                })

                user_text = result["text"].strip()

            if not user_text:
                st.warning("No speech detected. Please try again.")
                st.stop()

            st.success("Speech converted successfully!")

            st.subheader("📝 You said:")
            st.write(user_text)


            # STEP 2: GENERATE AI RESPONSE

            with st.spinner("🤖 Ollama is thinking..."):

                ai_response = ask_ollama(user_text)

            st.subheader("💬 Assistant Response:")
            st.write(ai_response)


            # STEP 3: GENERATE VOICE

            with st.spinner("🔊 ElevenLabs is generating your voice..."):

                audio_path = generate_voice(ai_response)

            st.success("Voice generated successfully!")

            st.subheader("🔊 Listen to your assistant")

            with open(audio_path, "rb") as audio_file:
                st.audio(
                    audio_file.read(),
                    format="audio/mp3"
                )


        except requests.exceptions.ConnectionError:

            st.error(
                "Unable to connect to Ollama or ElevenLabs. "
                "Check your connections."
            )

        except requests.exceptions.HTTPError as error:

            st.error(f"API request failed: {error}")

        except Exception as error:

            st.error(f"Something went wrong: {error}")


# ----------------------------------
# 8. FOOTER
# ----------------------------------

st.divider()

st.caption(
    "Personal AI Assistant | Whisper + Ollama + ElevenLabs"
)
