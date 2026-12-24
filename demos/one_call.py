import os

import httpx

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
KEY = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}

NEED = "I need a phone for photos, not more than 300. Suggest one, in two sentences."
CHEAPER = "Can you find something cheaper?"


def ask(*messages):
    contents = [{"role": role, "parts": [{"text": text}]} for role, text in messages]
    answer = httpx.post(URL, headers=KEY, json={"contents": contents}, timeout=30).raise_for_status().json()
    text, used = answer["candidates"][0]["content"]["parts"][0]["text"], answer["usageMetadata"]
    print(text, "\n   tokens:", used["promptTokenCount"], "in,", used["candidatesTokenCount"], "out\n")
    return text


first = ask(("user", NEED))
ask(("user", CHEAPER))
ask(("user", NEED), ("model", first), ("user", CHEAPER))
