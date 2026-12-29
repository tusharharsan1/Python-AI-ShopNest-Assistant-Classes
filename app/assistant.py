from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic_ai import Agent

from app.config import MODEL

RULES = """You are the ShopNest shopping assistant. Answer in a few short sentences.
Only help with shopping at ShopNest. Politely refuse anything else."""

agent = Agent(MODEL, instructions=RULES)

WORD_HINT = "The product the customer named, in one word, like sofa or lipstick. Leave it out if they named none"
PRICE_HINT = "The highest price the customer named. Leave it out if they named none"


class SearchCriteria(BaseModel):
    model_config = ConfigDict(extra="forbid")

    query: str | None = Field(default=None, pattern=r"^\S+$", description=WORD_HINT)
    max_price: float | None = Field(default=None, gt=0, description=PRICE_HINT)
    category: Literal["smartphones", "mobile-accessories"] | None = None


finder = Agent(MODEL, output_type=SearchCriteria, instructions="""Turn the customer's message into search criteria.
Always fill in query when they name a product, even when you also choose a category.""")
