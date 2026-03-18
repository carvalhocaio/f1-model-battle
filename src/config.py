from __future__ import annotations

from functools import lru_cache

from decouple import config

API_URL = "https://openrouter.ai/api/v1/chat/completions"
REQUEST_TIMEOUT = 30
QUESTION_PREVIEW_LENGTH = 80

SYSTEM_PROMPT = (
    "You are an expert Formula 1 analyst with deep knowledge of race strategy, "
    "aerodynamics, regulations, and the history of the sport. "
    "Give clear, accurate and concise answers."
)


@lru_cache(maxsize=1)
def get_api_key() -> str:
    return str(config("OPENROUTER_API_KEY"))


def get_headers() -> dict[str, str]:
    return {
        "Authorization": f"Bearer {get_api_key()}",
        "Content-Type": "application/json",
    }
