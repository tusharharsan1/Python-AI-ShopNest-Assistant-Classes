from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from pydantic_ai import FallbackExceptionGroup, UnexpectedModelBehavior

from app import shop
from app.assistant import agent, finder

app = FastAPI(title="ShopNest assistant")


@app.exception_handler(FallbackExceptionGroup)  # given: both models failed
async def model_is_busy(request, error):
    print("no answer from the model:", error.exceptions)  # a wrong key shows here, in the terminal
    return JSONResponse({"detail": "The assistant is busy. Please try again in a minute."}, 503)


@app.exception_handler(UnexpectedModelBehavior)  # given: the model broke our rules twice
async def not_understood(request, error):
    print("no good answer from the model:", error)
    return JSONResponse({"detail": "I could not understand what you are looking for"}, 422)


class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


@app.post("/api/v1/assistant/chat")
async def chat(body: ChatIn):
    result = await agent.run(body.message)
    return {"answer": result.output, "tokens": result.usage.total_tokens}


@app.post("/api/v1/assistant/find")
async def find(body: ChatIn):
    criteria = (await finder.run(body.message)).output
    if criteria.query is None:
        raise HTTPException(422, "What kind of product are you looking for?")
    return {"criteria": criteria, "products": await shop.search(criteria.query, criteria.max_price, criteria.category)}
