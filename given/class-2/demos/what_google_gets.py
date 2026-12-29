# given, Class 2: our price rule at home, and in the form that travels to Google. Start it with: python -m demos.what_google_gets
from pydantic_ai.profiles.google import GoogleJsonSchemaTransformer

from app.assistant import SearchCriteria

ours = SearchCriteria.model_json_schema()
print("in our class: ", ours["properties"]["max_price"]["anyOf"])
print("on its way:   ", GoogleJsonSchemaTransformer(ours).walk()["properties"]["max_price"]["anyOf"])
