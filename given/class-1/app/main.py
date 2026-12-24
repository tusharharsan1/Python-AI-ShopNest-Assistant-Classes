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


# TYPE IN CLASS
