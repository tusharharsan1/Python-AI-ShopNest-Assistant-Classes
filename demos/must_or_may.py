# given, Class 2: three ways to write one field
from pydantic import BaseModel, ValidationError


class A(BaseModel):
    query: str


class B(BaseModel):
    query: str | None


class C(BaseModel):
    query: str | None = None


for form in (A, B, C):
    for values in ({}, {"query": None}):
        try:
            print(form.__name__, values, "passes:", form.model_validate(values))
        except ValidationError as error:
            print(form.__name__, values, "ERROR:", error.errors()[0]["msg"])
