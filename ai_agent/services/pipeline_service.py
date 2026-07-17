from services.intent_service import detect_intent
from services.extraction_service import extract
from services.normalizer_service import normalize
from services.validation_service import validate
from services.correction_service import correct_text

def process_command(user_input):

    print("Original :", user_input)
    corrected_text = correct_text(user_input)
    print("Corrected :", corrected_text)
    intent_response = detect_intent(corrected_text)

    print("Intent Response :", intent_response)

    if not isinstance(intent_response, dict):

        return {
            "success": False,
            "error": "Intent service returned invalid response."
        }

    intent = intent_response.get("intent")
    if intent is None or intent == "unknown":

        return {
            "success": False,
            "error": "Unknown operation.",
            "speech": corrected_text
        }

    entity_response = extract(
        intent,
        corrected_text
    )

    print("Entity Response :", entity_response)

    if not isinstance(entity_response, dict):

        return {
            "success": False,
            "error": "Extraction service returned invalid response."
        }

    if "arguments" not in entity_response:

        return {
            "success": False,
            "error": "Unable to extract entities."
        }

    ai_json = {

        "tool": intent,

        "arguments": entity_response["arguments"]

    }
    # print("Raw JSON :", ai_json)
    # ai_json = normalize(ai_json)
    # print("Normalized :", ai_json)
    # validation = validate(ai_json)
    # print("Validation :", validation)
    validation = validate(ai_json)
    print(validation)
    return validation
