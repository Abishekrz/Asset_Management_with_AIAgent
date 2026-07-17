"""
Entity Extraction Service
"""

import os

from llm.qwen_client import client


PROMPT_FOLDER = "prompts/entities"


class EntityExtractor:

    def __init__(self):

        self.cache = {}

    def load_prompt(self, intent):

        if intent in self.cache:
            return self.cache[intent]

        path = os.path.join(
            PROMPT_FOLDER,
            f"{intent}.txt"
        )

        if not os.path.exists(path):

            raise Exception(
                f"No extraction prompt found for '{intent}'"
            )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            prompt = f.read()

        self.cache[intent] = prompt

        return prompt

    def extract(self, intent, user_input):

        prompt = self.load_prompt(intent)

        final_prompt = f"""
{prompt}

--------------------------------------------------

User Request

{user_input}

--------------------------------------------------

Return ONLY JSON.
"""

        return client.ask(final_prompt)


extractor = EntityExtractor()


def extract(intent, user_input):

    return extractor.extract(intent, user_input)