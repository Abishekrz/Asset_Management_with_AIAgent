import json
import ollama

from config import (
    OLLAMA_MODEL,
    OLLAMA_HOST,
    TEMPERATURE,
    SYSTEM_PROMPT_FILE
)

with open(SYSTEM_PROMPT_FILE, "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


class QwenClient:

    def __init__(self):
        self.model = OLLAMA_MODEL

        self.client = ollama.Client(
            host=OLLAMA_HOST
        )

    def ask(self, prompt):

        response = self.client.chat(

            model=self.model,

            format="json",

            options={
                "temperature": TEMPERATURE
            },

            messages=[

                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ]

        )

        return json.loads(
            response["message"]["content"]
        )


client = QwenClient()