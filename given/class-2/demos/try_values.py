# given, Class 2: values go into our form without any model. Start it with: python -m demos.try_values
from pydantic import ValidationError

from app.assistant import SearchCriteria

for values in [{"query": "phone", "max_price": "300"},
               {"query": "phone", "max_price": "three hundred"},
               {"query": "phone", "max_price": 0},
               {"query": "gaming phone"},
               {"query": "phone", "budget": 200}]:
    try:
        print(values, "\n   passes:", repr(SearchCriteria.model_validate(values)))
    except ValidationError as error:
        print(values, "\n   ERROR: ", error.errors()[0]["msg"])
