from __future__ import annotations

import httpx
from .base import LLMProvider


class ClaudeLLMProvider(LLMProvider):
    name = "claude"

    def __init__(self, api_key: str, model: str, base_url: str = "", max_tokens: int = 1200):
        self.api_key = api_key
        self.model = model
        self.base_url = (base_url or "https://api.anthropic.com").rstrip("/")
        self.max_tokens = max_tokens

    async def generate(self, system_prompt: str, user_prompt: str, *, temperature: float = 0.1) -> str:
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY is not configured for Claude provider")

        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }
        payload = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "temperature": temperature,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(f"{self.base_url}/v1/messages", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()

        content = data.get("content", [])
        texts = [c.get("text", "") for c in content if c.get("type") == "text"]
        return "\n".join(t for t in texts if t).strip() or "No response generated."
