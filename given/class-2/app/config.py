# given
from pydantic_ai.models.fallback import FallbackModel

# The second model is asked when the first one gives an error, like 429 or 503. Both have a free tier.
MODEL = FallbackModel("google:gemini-3.5-flash-lite", "google:gemini-3.1-flash-lite")
