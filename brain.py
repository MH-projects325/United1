import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_united1(prompt):

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3",
            "prompt": f"""
You are United1, a helpful AI assistant.
Be concise and natural.

User: {prompt}
United1:
""",
            "stream": False
        }
    )

    return response.json()["response"]