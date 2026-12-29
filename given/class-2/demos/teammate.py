# given, Class 2: the quick version of a teammate
import os

import httpx
from pydantic import BaseModel

CATALOG = os.environ.get("CATALOG_URL", "http://localhost:8000")
MESSAGE = "Show me a phone up to $200"
# The model was asked: "Find the product and the highest price in this message. Answer only with JSON."
# These are its three real answers to the same message.
ANSWERS = ['{"product": "phone", "highest_price": 200}',
           '{"product": "phone", "highest_price": 200}',
           '{"product": "phone", "highest price": 200}']


class Wish(BaseModel):
    product: str
    highest_price: int | None = None


for number, answer in enumerate(ANSWERS, 1):
    wish = Wish.model_validate_json(answer)
    search = {"query": wish.product, "max_price": wish.highest_price, "size": 6}
    page = httpx.post(f"{CATALOG}/api/v1/products/search", json=search).raise_for_status().json()
    print(f"\nRun {number}: {MESSAGE}")
    for item in page["items"]:
        print(f"   {item['title']:42} ${item['price']}")
