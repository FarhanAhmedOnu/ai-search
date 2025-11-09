import requests
import json
from config import OLLAMA_MODEL, OLLAMA_API_URL

def ollama_chat(prompt: str) -> str:
    """Send a prompt to the local Ollama model and return the output text."""
    response = requests.post(OLLAMA_API_URL, json={"model": OLLAMA_MODEL, "prompt": prompt}, stream=True)
    full_response = ""
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "response" in data:
                print(data["response"], end="", flush=True)
                full_response += data["response"]
    print()  # newline
    return full_response.strip()