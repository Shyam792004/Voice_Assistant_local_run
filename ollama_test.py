
import requests

url = "http://localhost:11434/api/chat"

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Explain technical concepts in simple English."
    }
]

print("===== Personal AI Assistant =====")
print("Type 'exit' to stop.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Assistant: Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": "llama3.2:1b",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()
        answer = result["message"]["content"]

        print("\nAssistant:", answer, "\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except requests.exceptions.ConnectionError:
        print("Error: Cannot connect to Ollama. Is it running?")

    except requests.exceptions.Timeout:
        print("Error: Ollama took too long to respond.")

    except requests.exceptions.RequestException as e:
        print("API Error:", e)

    except (KeyError, ValueError):
        print("Error: Unexpected response from Ollama.")
