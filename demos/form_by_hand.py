# given, Class 2: the same form without Pydantic AI. Start it with: python -m demos.form_by_hand
import os

import httpx

from app.assistant import SearchCriteria

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
KEY = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}

form = {"name": "search_form", "description": "The search criteria", "parametersJsonSchema": SearchCriteria.model_json_schema()}
body = {"contents": [{"role": "user", "parts": [{"text": "Show me a phone up to $200"}]}],
        "tools": [{"functionDeclarations": [form]}],
        "toolConfig": {"functionCallingConfig": {"mode": "ANY"}}}  # the model must fill in the form
answer = httpx.post(URL, headers=KEY, json=body, timeout=30).raise_for_status().json()
filled = answer["candidates"][0]["content"]["parts"][0]["functionCall"]["args"]

print("Gemini filled in:", filled)
print("after our check: ", repr(SearchCriteria.model_validate(filled)))
