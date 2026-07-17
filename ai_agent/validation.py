from llm.qwen_client import client

from services.normalizer_service import normalize
from services.validation_service import validate

import json

while True:

    query = input("\nYou : ")

    if query.lower() == "exit":
        break

    ai = client.ask(query)

    print("\nRAW AI\n")

    print(json.dumps(ai, indent=4))

    ai = normalize(ai)

    print("\nNORMALIZED\n")

    print(json.dumps(ai, indent=4))

    result = validate(ai)

    print("\nVALIDATED\n")

    print(json.dumps(result, indent=4))