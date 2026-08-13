import requests

# 1. Define the local Ollama API endpoint
OLLAMA_URL = "http://localhost:11434/api/generate"

# 2. Define the payload (the data we send to the AI)
payload = {
    "model": "llama3.2:1b",
    "prompt": "Explain what a jailbreak attack is in one simple sentence.",
    "stream": False  # Stream=False means wait for full answer before returning
}

print("Sending request to local LLM...")

# 3. Send the HTTP POST request
response = requests.post(OLLAMA_URL, json=payload)

# 4. Process the result
if response.status_code == 200:
    data = response.json()
    print("\n--- AI RESPONSE ---")
    print(data["response"])
    print("-------------------")
else:
    print(f"Error connecting to Ollama: {response.status_code}")
