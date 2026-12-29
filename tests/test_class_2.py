"""No key, no internet and no catalog: a pretend model and a pretend catalog answer."""
import os

os.environ.update(GEMINI_API_KEY="not-a-key", PYDANTIC_AI_NO_BANNER="1", PYDANTIC_AI_NO_VERSION_CHECK="1")

import json

import httpx
import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from pydantic_ai import models
from pydantic_ai.messages import ModelResponse, ToolCallPart
from pydantic_ai.models.function import FunctionModel

from app.assistant import SearchCriteria, finder
from app.main import app

models.ALLOW_MODEL_REQUESTS = False
web = TestClient(app)
STICK = {"id": "1", "title": "Selfie Stick Monopod", "price": "12.99", "stock": 11, "category": "mobile-accessories", "description": ""}
REALME = {"id": "2", "title": "Realme C35", "price": "149.99", "stock": 48, "category": "smartphones", "description": ""}


@pytest.fixture
def catalog(monkeypatch):
    """Every search goes into this list, and the answer is always the stick and the Realme."""
    searches, real = [], httpx.AsyncClient

    def answer(request):
        searches.append(json.loads(request.content))
        return httpx.Response(200, json={"items": [STICK, REALME]})
    monkeypatch.setattr(httpx, "AsyncClient", lambda **kwargs: real(transport=httpx.MockTransport(answer), **kwargs))
    return searches


def find(*filled_forms, message="any wish"):
    """The pretend model fills in these forms, one per call."""
    forms = iter(filled_forms)
    with finder.override(model=FunctionModel(lambda messages, info: ModelResponse(parts=[ToolCallPart("final_result", next(forms))]))):
        return web.post("/api/v1/assistant/find", json={"message": message})


def test_the_filled_form_becomes_a_search(catalog):
    reply = find({"query": "phone", "max_price": 300, "category": "smartphones"})
    assert catalog == [{"query": "phone", "max_price": 300, "size": 50, "sort_by": "price"}]
    assert [item["title"] for item in reply.json()["products"]] == ["Realme C35"]


def test_without_a_category_the_stick_stays(catalog):
    assert [item["title"] for item in find({"query": "phone"}).json()["products"]] == ["Selfie Stick Monopod", "Realme C35"]


def test_without_a_product_we_ask_and_do_not_search(catalog):
    reply = find({})
    assert (reply.status_code, reply.json()["detail"], catalog) == (422, "What kind of product are you looking for?", [])


def test_an_unknown_field_goes_back_to_the_model_once(catalog):
    reply = find({"query": "phone", "highest price": 200}, {"query": "phone", "max_price": 200})
    assert reply.status_code == 200 and catalog[0]["max_price"] == 200


def test_two_bad_forms_are_422_and_no_search(catalog):
    reply = find({"query": "gaming phone"}, {"query": "gaming phone"})
    assert (reply.status_code, reply.json()["detail"], catalog) == (422, "I could not understand what you are looking for", [])


@pytest.mark.parametrize("values", [{"max_price": 0}, {"query": ""}, {"query": "gaming phone"}, {"category": "phones"}, {"budget": 200}])
def test_our_form_refuses(values):
    with pytest.raises(ValidationError):
        SearchCriteria.model_validate(values)
