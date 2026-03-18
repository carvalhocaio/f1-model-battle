import time

import requests
from decouple import config

from src.display import console

OPENROUTER_API_KEY = config("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
}

SYSTEM_PROMPT = (
    "You are an expert Formula 1 analyst with deep knowledge of race strategy, "
    "aerodynamics,  regulations, and the history of the sport. "
    "Give clear, accurate and concise answers."
)


def query_model(model_id: str, question: str) -> dict:
    """Send a question to a specific model and return the result with metadata."""
    payload = {
        "model": model_id,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question},
        ],
    }

    start = time.time()

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=30)
        response.raise_for_status()
        elapsed = time.time() - start

        data = response.json()
        choice = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})

        return {
            "success": True,
            "answer": choice,
            "elapsed": elapsed,
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        }

    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out."}
    except requests.exceptions.HTTPError as e:
        return {"success": False, "error": f"HTTP error: {e.response.status_code}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


def run_battle(question: str, models: list[dict]) -> list[dict]:
    """Run the same question against all models and collect results."""
    results = []

    for model in models:
        with console.status(
            f"[dim]Querying [bold]{model['label']}[/bold]...[/dim]",
            spinner="dots",
        ):
            result = query_model(model["id"], question)
        result["model_id"] = model["id"]
        result["model_label"] = model["label"]
        results.append(result)

    return results
