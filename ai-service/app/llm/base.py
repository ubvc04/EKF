from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class LLMProvider(ABC):
    name: str = "base"

    @abstractmethod
    async def generate(self, system_prompt: str, user_prompt: str, *, temperature: float = 0.1) -> str:
        raise NotImplementedError

    def info(self) -> dict[str, Any]:
        return {"provider": self.name}
