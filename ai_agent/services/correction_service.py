import json
import ollama

from config import OLLAMA_MODEL

with open("prompts/correction.txt","r",encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


def correct_text(text):

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {
                "role":"system",
                "content":SYSTEM_PROMPT
            },
            {
                "role":"user",
                "content":text
            }
        ]
    )

    data = json.loads(response["message"]["content"])

    if "corrected_text" in data:
        return data["corrected_text"]

    print("Correction response:", data)
    return text