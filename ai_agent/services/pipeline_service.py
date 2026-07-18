import re

from services.intent_service import detect_intent
from services.extraction_service import extract
from services.normalizer_service import normalize
from services.validation_service import validate
from services.correction_service import correct_text

NAVIGATION_ROUTE_MAP = {
    "asset": "/asset",
    "assets": "/asset",
    "employee": "/employee",
    "employees": "/employee",
    "emplolyee": "/employee",
    "issue": "/issue",
    "issues": "/issue",
    "scrape": "/scrape",
    "scrap": "/scrape",
    "scraps": "/scrape",
    "return": "/return",
    "returns": "/return",
    "category": "/category",
    "categories": "/category",
    "dashboard": "/dashboard"
}


def _detect_navigation_route(user_input):
    text = (user_input or "").strip().lower()
    if not text:
        return None

    patterns = [
        r"\b(?:go|move|open|show|navigate|switch|take me to|jump to|take me|go to)\s+(?:to\s+)?(?:the\s+)?(?:page\s+for\s+)?([a-z]+)",
        r"\b(?:go|move|open|show|navigate|switch|take me to|jump to|take me|go to)\s+(?:the\s+)?([a-z]+)\s+page",
        r"\b(?:go|move|open|show|navigate|switch|take me to|jump to|take me|go to)\s+(?:to\s+)?(?:the\s+)?([a-z]+)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            target = match.group(1).strip()
            return NAVIGATION_ROUTE_MAP.get(target)

    return None


def process_command(user_input):

    print("Original :", user_input)
    corrected_text = correct_text(user_input)
    print("Corrected :", corrected_text)

    navigation_route = _detect_navigation_route(corrected_text)
    if navigation_route:
        if correct_text=="":
            corrected_text=user_input
        return {
            "success": True,
            "action": "navigate_page",
            "page": navigation_route,
            "tool": "navigate_page",
            "arguments": {},
            "message": corrected_text
        }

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

    if isinstance(entity_response, dict):
        if "arguments" in entity_response:
            extracted_arguments = entity_response["arguments"]
        elif entity_response.get("success") is False and "error" in entity_response:
            return entity_response
        else:
            extracted_arguments = entity_response
    else:
        return {
            "success": False,
            "error": "Extraction service returned invalid response."
        }

    ai_json = {
        "tool": intent,
        "arguments": extracted_arguments
    }

    validation = validate(ai_json)
    print(validation)
    return validation
