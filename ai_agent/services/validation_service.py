"""
Validation Service

Validates the JSON returned by the AI before it is sent to
the Asset Management backend.
"""

from typing import Dict, List


SCHEMA = {

    "add_employee": {

        "required": [
            "employee_name",
            "email",
            "department",
            "branch"
        ],

        "optional": [
            "status",
            "joined_at"
        ]

    },

    "update_employee": {

        "required": [],

        "optional": [
            "employee_id",
            "current_employee_name",
            "employee_name",
            "email",
            "department",
            "branch",
            "status",
            "joined_at"
        ]

    },

    "delete_employee": {

        "required": [
            "employee_name"
        ],

        "optional": [
            "employee_id"
        ]

    },

    "search_employee": {

        "required": [],

        "optional": [
            "employee_name",
            "email",
            "department",
            "branch",
            "status"
        ]

    },

    "add_category": {

        "required": [
            "category_name"
        ],

        "optional": []

    },

    "update_category": {

        "required": [
            "category_name"
        ],

        "optional": [
            "category_id",
            "current_category_name"
        ]

    },

    "delete_category": {

        "required": [
            "category_name"
        ],

        "optional": ["category_id"]

    },

    "search_category": {

        "required": [],

        "optional": [
            "category_name"
        ]

    },

    "add_asset": {

        "required": [
            "asset_name",
            "serial_number",
            "category"
        ],

        "optional": [
            "make",
            "model",
            "purchase_date",
            "purchase_price",
            "status",
            "warranty"
        ]

    },

    "update_asset": {

        "required": [
            "serial_number"
        ],

        "optional": [
            "asset_name",
            "make",
            "model",
            "purchase_date",
            "purchase_price",
            "status",
            "category",
            "warranty"
        ]

    },

    "delete_asset": {

        "required": [
            "serial_number"
        ],

        "optional": []

    },

    "search_asset": {

        "required": [],

        "optional": [
            "asset_name",
            "serial_number",
            "make",
            "model",
            "category",
            "status"
        ]

    },

    "issue_asset": {

        "required": [
            "serial_number",
            "employee_name"
        ],

        "optional": [
            "issue_date",
            "return_date",
            "reason"
        ]

    },

    "return_asset": {

        "required": [
            "serial_number"
        ],

        "optional": [
            "return_date"
        ]

    },

    "scrape_asset": {

        "required": [
            "serial_number"
        ],

        "optional": [
            "scrape_date",
            "reason"
        ]

    }

}


def validate(ai_response: Dict):

    if "tool" not in ai_response:

        return {
            "success": False,
            "error": "Missing tool."
        }

    tool = ai_response["tool"]

    if tool not in SCHEMA:

        return {
            "success": False,
            "error": f"Unknown tool : {tool}"
        }

    arguments = ai_response.get("arguments", {})

    required = SCHEMA[tool]["required"]

    optional = SCHEMA[tool]["optional"]

    allowed = required + optional

    missing = []

    illegal = []

    for field in required:

        if field not in arguments or arguments[field] in [None, ""]:

            missing.append(field)

    if tool == "update_category" and not any(
        arguments.get(field) for field in [
            "category_id",
            "current_category_name"
        ]
    ):
        missing.append("category_id or current_category_name")

    if tool == "update_employee" and not any(
        arguments.get(field) for field in [
            "employee_id",
            "current_employee_name"
        ]
    ):
        missing.append("employee_id or current_employee_name")

    for field in arguments:

        if field not in allowed:

            illegal.append(field)

    if missing:

        return {

            "success": False,

            "error": f"Missing required fields: {', '.join(missing)}",

            "missing": missing

        }

    normalized_arguments = dict(arguments)

    for field in optional:
        if field not in normalized_arguments:
            normalized_arguments[field] = None

    if illegal:

        return {

            "success": False,

            "intent": tool,

            "tool": tool,

            "arguments": normalized_arguments,

            "errors": [
                f"Illegal field(s): {', '.join(illegal)}"
            ],

            "warnings": []

        }

    return {

        "success": True,

        "intent": tool,

        "tool": tool,

        "arguments": normalized_arguments,

        "errors": [],

        "warnings": []

    }
