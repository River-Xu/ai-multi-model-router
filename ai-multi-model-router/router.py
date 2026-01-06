from __future__ import annotations

from dataclasses import dataclass
from typing import Dict

from llm_client import LLMClient


@dataclass
class RoutedResponse:
    strategy: str
    prompt: str
    responses: Dict[str, str]


def route(prompt: str, strategy: str, clients: Dict[str, LLMClient]) -> RoutedResponse:
    strategy = (strategy or "").strip()

    if strategy == "compare":
        # Compare across all configured clients (stub if not configured)
        responses = {name: c.chat(prompt) for name, c in clients.items()}
        return RoutedResponse(strategy=strategy, prompt=prompt, responses=responses)

    if strategy == "cheap_first":
        # Example: pick the first available among cheaper providers
        for name in ["deepseek", "openai", "claude"]:
            if name in clients:
                return RoutedResponse(strategy=strategy, prompt=prompt, responses={name: clients[name].chat(prompt)})
        raise ValueError("No client available")

    if strategy == "quality_first":
        # Example: pick higher quality provider first
        for name in ["openai", "claude", "deepseek"]:
            if name in clients:
                return RoutedResponse(strategy=strategy, prompt=prompt, responses={name: clients[name].chat(prompt)})
        raise ValueError("No client available")

    raise ValueError(f"Unknown strategy: {strategy}")
