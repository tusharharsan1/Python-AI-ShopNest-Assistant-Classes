# given, Class 2: what happens when the price may not be missing? Start it with: python -m demos.price_is_a_must
from pydantic import Field

from app.assistant import SearchCriteria, finder


class MustCriteria(SearchCriteria):
    max_price: int = Field(gt=0, description="The highest price")


print(repr(finder.run_sync("Show me a phone", output_type=MustCriteria).output))
