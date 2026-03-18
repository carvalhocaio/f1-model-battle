from __future__ import annotations

import time
from collections.abc import Callable

import requests

from src.config import API_URL, REQUEST_TIMEOUT, SYSTEM_PROMPT, get_headers
from src.schemas import BattleResult, Model


def query_model(model: Model, question: str) -> BattleResult:
    payload = {
        "model": model.id,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    }

    start = time.time()

    try:
        response = requests.post(
            API_URL,
            headers=get_headers(),
            json=payload,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        elapsed = time.time() - start

        data = response.json()
        choice = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})

        return BattleResult(
            model=model,
            success=True,
            answer=choice,
            elapsed=elapsed,
            prompt_tokens=usage.get("prompt_tokens", 0),
            completion_tokens=usage.get("completion_tokens", 0),
            total_tokens=usage.get("total_tokens", 0),
        )

    except requests.exceptions.Timeout:
        return BattleResult(model=model, success=False, error="Request timed out.")
    except requests.exceptions.HTTPError as e:
        return BattleResult(
            model=model,
            success=False,
            error=f"HTTP error: {e.response.status_code}",
        )
    except Exception as e:
        return BattleResult(model=model, success=False, error=str(e))


def run_battle(
    question: str,
    models: list[Model],
    *,
    on_status: Callable[[str], object] | None = None,
) -> list[BattleResult]:
    results: list[BattleResult] = []

    for model in models:
        if on_status:
            on_status(model.label)

        result = query_model(model, question)
        results.append(result)

    return results
