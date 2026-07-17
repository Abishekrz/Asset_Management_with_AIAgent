from llm.qwen_client import client


with open(
    "prompts/intent_prompt.txt",
    encoding="utf8"
) as f:

    INTENT_PROMPT = f.read()


def detect_intent(user_input):

    prompt = INTENT_PROMPT + "\n\nUser\n\n" + user_input

    return client.ask(prompt)