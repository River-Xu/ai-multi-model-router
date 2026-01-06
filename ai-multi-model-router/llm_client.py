from __future__ import annotations

from openai import OpenAI
from models import ProviderConfig


class LLMClient:
    """OpenAI-compatible chat client wrapper with a safe stub fallback."""

    def __init__(self, cfg: ProviderConfig):
        self.cfg = cfg

    def available(self) -> bool:
        return bool(self.cfg.api_key and self.cfg.base_url and self.cfg.model)

    def chat(self, prompt: str) -> str:
        # Local stub: makes the project runnable without keys (good for demos/tests)
        if not self.available():
            return f"[{self.cfg.name.upper()}-STUB] {prompt}"

        client = OpenAI(api_key=self.cfg.api_key, base_url=self.cfg.base_url)
        resp = client.chat.completions.create(
            model=self.cfg.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        return resp.choices[0].message.content.strip()
