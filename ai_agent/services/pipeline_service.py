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

    "return": "/issue",
    "returns": "/issue",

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

            route = NAVIGATION_ROUTE_MAP.get(target)

            if route:
                return route

    return None


def process_command(user_input):

    print("\n================================")
    print("VOICE COMMAND")
    print("================================")

    print("Original :", user_input)

    # =========================================
    # STEP 1 — Correct Whisper transcription
    # =========================================

    corrected_text = correct_text(user_input)

    if not corrected_text:
        corrected_text = user_input

    print("Corrected :", corrected_text)

    # =========================================
    # STEP 2 — Navigation
    # =========================================

    navigation_route = _detect_navigation_route(
        corrected_text
    )

    if navigation_route:

        return {
            "success": True,
            "action": "navigate_page",
            "page": navigation_route,
            "tool": "navigate_page",
            "arguments": {},
            "message": corrected_text
        }

    # =========================================
    # STEP 3 — Intent Detection
    # =========================================

    intent_response = detect_intent(
        corrected_text
    )

    print(
        "Intent Response :",
        intent_response
    )

    if not isinstance(intent_response, dict):

        return {
            "success": False,
            "error": "Intent service returned invalid response.",
            "speech": corrected_text
        }

    intent = intent_response.get("intent")

    if not intent or intent == "unknown":

        return {
            "success": False,
            "action": "clarification",
            "error": "I could not understand what operation you want.",
            "speech": corrected_text
        }

    # =========================================
    # STEP 4 — Entity Extraction
    # =========================================

    entity_response = extract(
        intent,
        corrected_text
    )

    print(
        "Entity Response :",
        entity_response
    )

    if not isinstance(entity_response, dict):

        return {
            "success": False,
            "error": "Extraction service returned invalid response.",
            "speech": corrected_text
        }

    if "arguments" in entity_response:

        extracted_arguments = (
            entity_response["arguments"]
        )

    elif entity_response.get("success") is False:

        return entity_response

    else:

        extracted_arguments = entity_response

    # =========================================
    # STEP 5 — Build AI command
    # =========================================

    ai_json = {
        "tool": intent,
        "arguments": extracted_arguments
    }

    print(
        "Raw AI JSON :",
        ai_json
    )

    # =========================================
    # STEP 6 — Normalize
    # =========================================

    normalized = normalize(ai_json)

    print(
        "Normalized :",
        normalized
    )

    # =========================================
    # STEP 7 — Validate
    # =========================================

    validation = validate(normalized)

    print(
        "Validation :",
        validation
    )

    return validation