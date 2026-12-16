# Personal AI Voice Assistant

An AI-powered voice assistant built using Python, Streamlit, Hugging Face Whisper, Ollama, and ElevenLabs.

The application converts speech into text, generates intelligent responses using a locally running LLM, and converts the response into speech.

## Features

- **Speech-to-Text:** Uses Whisper Tiny from Hugging Face.
- **AI Responses:** Uses the Llama 3.2 1B model through Ollama.
- **Text-to-Speech:** Uses ElevenLabs for natural voice generation.
- **Interactive UI:** Built using Streamlit.
- **Local LLM:** Runs AI inference locally through Ollama.

## Tech Stack

- Python
- Streamlit
- Hugging Face Transformers
- Whisper Tiny
- Ollama
- Llama 3.2 1B
- ElevenLabs API
- PyTorch

## Project Workflow

1. User records a voice message.
2. Whisper converts speech into text.
3. Ollama generates an AI response.
4. ElevenLabs converts the response into speech.
5. Streamlit displays the response and plays the generated audio.

## Prerequisites

- Python 3.12
- Ollama
- ElevenLabs API key
- FFmpeg, if required by your audio-processing setup

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PersonalAIAssistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and run Ollama

Download Ollama from https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running.

### 5. Configure ElevenLabs API key

Create a `.env` file in the project root:

```env
ELEVENLABS_API_KEY=your_elevenlabs_api_key_here
```

Never upload your real API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

## Project Structure

```text
PersonalAIAssistant/
│
├── app.py
├── main.py
├── services/
├── utils/
├── assets/
├── outputs/
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

## Future Improvements

- Conversation memory
- Improved voice interaction
- Additional LLM support
- Better error handling
- Enhanced user interface

## Author

Built as a personal learning project to explore local LLMs, speech recognition, and AI-powered voice applications.
