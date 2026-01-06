from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Dict
import os
from dotenv import load_dotenv


@dataclass(frozen=True)
class ProviderConfig:
    name: str
    api_key: Optional[str]
    base_url: Optional[str]
    model: Optional[str]


def load_provider_configs() -> Dict[str, ProviderConfig]:
    """Load provider configs from environment variables (.env supported)."""
    load_dotenv(override=False)

    return {
        "openai": ProviderConfig(
            name="openai",
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        ),
        "deepseek": ProviderConfig(
            name="deepseek",
            api_key=os.getenv("DEEPSEEK_API_KEY"),
            base_url=os.getenv("DEEPSEEK_BASE_URL"),
            model=os.getenv("DEEPSEEK_MODEL"),
        ),
        "claude": ProviderConfig(
            name="claude",
            api_key=os.getenv("CLAUDE_API_KEY"),
            base_url=os.getenv("CLAUDE_BASE_URL"),
            model=os.getenv("CLAUDE_MODEL"),
        ),
    }
