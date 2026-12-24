"""No key and no internet: a pretend model answers."""
import os

os.environ.update(GEMINI_API_KEY="not-a-key", PYDANTIC_AI_NO_BANNER="1", PYDANTIC_AI_NO_VERSION_CHECK="1")

import pytest
from fastapi.testclient import TestClient
from pydantic_ai import ModelHTTPError, models
from pydantic_ai.messages import ModelResponse, TextPart
from pydantic_ai.models.fallback import FallbackModel
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.models.test import TestModel

from app.assistant import RULES, agent
from app.main import app

models.ALLOW_MODEL_REQUESTS = False
CHAT = "/api/v1/assistant/chat"
web = TestClient(app)


def test_the_assistant_answers_and_counts_tokens():
    with agent.override(model=TestModel(custom_output_text="What is your budget?")):
        reply = web.post(CHAT, json={"message": "Suggest a phone for me"})
    assert reply.status_code == 200 and reply.json()["answer"] == "What is your budget?" and reply.json()["tokens"] > 0


@pytest.mark.parametrize("message", ["", "a" * 1001])
def test_an_empty_or_huge_message_never_reaches_the_model(message):
    model = TestModel()
    with agent.override(model=model):
        assert web.post(CHAT, json={"message": message}).status_code == 422
    assert model.last_model_request_parameters is None


def test_our_rules_go_with_every_message():
    seen = []

    def answer(messages, info):
        seen.append(info.instructions)
        return ModelResponse(parts=[TextPart("hi")])
    with agent.override(model=FunctionModel(answer)):
        web.post(CHAT, json={"message": "hello"})
    assert RULES in seen[0]


def test_when_both_models_are_busy_the_customer_gets_503():
    def busy(messages, info):
        raise ModelHTTPError(503, "gemini")
    with agent.override(model=FallbackModel(FunctionModel(busy), FunctionModel(busy))):
        reply = web.post(CHAT, json={"message": "hi"})
    assert reply.status_code == 503 and "try again" in reply.json()["detail"]
