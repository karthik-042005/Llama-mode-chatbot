import requests

with open("knowledge.txt", "r", encoding="utf-8") as file:
    knowledge = file.read()

def ask_llama(question):
    prompt = f"""
You are the AI assistant for Karthik Sweets.

Answer ONLY using the knowledge below.

Knowledge:
{knowledge}

Customer Question:
{question}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]