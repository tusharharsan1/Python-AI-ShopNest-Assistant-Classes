from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from pydantic_ai import FallbackExceptionGroup

from app.assistant import agent

app = FastAPI(title="ShopNest assistant")


@app.exception_handler(FallbackExceptionGroup)  # given: both models failed
async def model_is_busy(request, error):
    print("no answer from the model:", error.exceptions)  # a wrong key shows here, in the terminal
    return JSONResponse({"detail": "The assistant is busy. Please try again in a minute."}, 503)


class ChatIn(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


@app.post("/api/v1/assistant/chat")
async def chat(body: ChatIn):
    result = await agent.run(body.message)
    return {"answer": result.output, "tokens": result.usage.total_tokens}
