# given
import os

import httpx
from fastapi import HTTPException

CATALOG = os.environ.get("CATALOG_URL", "http://localhost:8000")


async def search(word: str, max_price: float | None, category: str | None = None) -> list[dict]:
    """The five cheapest products of our catalog for this word."""
    wish = {"query": word, "max_price": max_price, "size": 50, "sort_by": "price"}
    try:
        async with httpx.AsyncClient(base_url=CATALOG, timeout=5) as catalog:
            page = (await catalog.post("/api/v1/products/search", json=wish)).raise_for_status().json()
    except httpx.HTTPError:
        raise HTTPException(503, "The shop is not answering right now")
    items = [item for item in page["items"] if category in (None, item["category"])]
    return [{key: item[key] for key in ("id", "title", "price", "stock", "category")} for item in items[:5]]
