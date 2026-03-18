from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Model:
    id: str
    label: str


@dataclass(frozen=True)
class Question:
    id: int
    topic: str
    question: str


@dataclass(frozen=True)
class BattleResult:
    model: Model
    success: bool
    answer: str = ""
    error: str = ""
    elapsed: float = 0.0
    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0
