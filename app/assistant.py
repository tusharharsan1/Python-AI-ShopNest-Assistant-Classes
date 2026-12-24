from pydantic_ai import Agent

from app.config import MODEL

RULES = """You are the ShopNest shopping assistant. Answer in a few short sentences.
Only help with shopping at ShopNest. Politely refuse anything else."""

agent = Agent(MODEL, instructions=RULES)
