import os

import httpx

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
KEY = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}

NEED = "I need a phone for photos, not more than 300. Suggest one, in two sentences."
CHEAPER = "Can you find something cheaper?"


# TYPE IN CLASS
