import json

from services.pipeline_service import process_command

while True:

    query = input("\nYou : ")

    if query.lower() == "exit":
        break

    result = process_command(query)

    print()

    print(json.dumps(result, indent=4))