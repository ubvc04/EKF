from app.core.config import settings
from .base import LLMProvider
from .mock_provider import MockLLMProvider
from .claude_provider import ClaudeLLMProvider


def get_llm_provider() -> LLMProvider:
    provider = (settings.llm_provider or "mock").lower().strip()
    if provider == "claude":
        return ClaudeLLMProvider(
            api_key=settings.anthropic_api_key,
            model=settings.anthropic_model,
            base_url=settings.anthropic_base_url,
            max_tokens=settings.anthropic_max_tokens,
        )
    return MockLLMProvider()
