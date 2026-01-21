import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:4b"


def chat_with_gemma(prompt: str) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code != 200:
        return "Error: Unable to get response from Gemma."

    data = response.json()
    return data.get("response", "")


def main():
    print("🤖 Gemma 3 4B Chatbot (Local)")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        reply = chat_with_gemma(user_input)
        print(f"Gemma: {reply}\n")


if __name__ == "__main__":
    main()
  
