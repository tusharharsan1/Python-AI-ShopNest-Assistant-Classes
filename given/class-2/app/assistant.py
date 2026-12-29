from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic_ai import Agent

from app.config import MODEL

RULES = """You are the ShopNest shopping assistant. Answer in a few short sentences.
Only help with shopping at ShopNest. Politely refuse anything else."""

agent = Agent(MODEL, instructions=RULES)

WORD_HINT = "The product the customer named, in one word, like sofa or lipstick"
PRICE_HINT = "The highest price the customer named. Leave it out if they named none"

# TYPE IN CLASS
