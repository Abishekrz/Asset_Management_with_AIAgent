import requests

NODE_SERVER = "http://localhost:3000"


def execute(validation):

    if not validation["success"]:
        return validation

    response = requests.post(

        NODE_SERVER + "/api/ai/execute",

        json=validation

    )

    return response.json()