"""
Normalizer Service

Converts AI-generated synonyms into the
official Asset Management schema.
"""

TOOL_ALIASES = {

    "add_product": "add_asset",
    "update_product": "update_asset",
    "delete_product": "delete_asset",
    "search_product": "search_asset",

    "create_category": "add_category",
    "create_employee": "add_employee",

    "assign_asset": "issue_asset",

    "scrap_product": "scrape_asset"
}


FIELD_ALIASES = {

    "product_name": "asset_name",
    "item_name": "asset_name",
    "name": "asset_name",

    "price": "purchase_price",
    "cost": "purchase_price",
    "costing": "purchase_price",
    "amount": "purchase_price",

    "category_name": "category_name",

    "employee": "employee_name",
    "staff_name": "employee_name",

    "asset": "serial_number",
    "asset_serial": "serial_number",

    "issued_date": "issue_date"
}

VALUE_ALIASES = {
    "available": "IN_STOCK",
    "in stock": "IN_STOCK",
    "instock": "IN_STOCK",

    "issued": "ISSUED",

    "repair": "REPAIRED",
    "repaired": "REPAIRED",

    "scrapped": "SCRAPPED",

    "active": "ACTIVE",
    "inactive": "INACTIVE",

    "yes": "YES",
    "no": "NO",
    "true": "YES",
    "false": "NO"
}


def normalize(ai_response):
    # print(ai_response)
    if "tool" not in ai_response:
        return ai_response

    tool = ai_response["tool"]

    if tool in TOOL_ALIASES:
        ai_response["tool"] = TOOL_ALIASES[tool]

    arguments = ai_response.get("arguments", {})

    normalized = {}

    for key, value in arguments.items():

        if key in FIELD_ALIASES:

            normalized[FIELD_ALIASES[key]] = value

        else:

            normalized[key] = value

    ai_response["arguments"] = normalized
    # print(ai_response)

    return ai_response