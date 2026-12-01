from __future__ import annotations

import json
import re
from .base import LLMProvider


class MockLLMProvider(LLMProvider):
    name = "mock"

    async def generate(self, system_prompt: str, user_prompt: str, *, temperature: float = 0.1) -> str:
        # Deterministic, grounded mock: summarize provided context blocks.
        question_match = re.search(r"QUESTION:\n(.*?)\n\nCONTEXT:", user_prompt, re.DOTALL)
        question = question_match.group(1).strip() if question_match else "your question"
        context_match = re.search(r"CONTEXT:\n(.*?)\n\nINSTRUCTIONS:", user_prompt, re.DOTALL)
        context = context_match.group(1).strip() if context_match else ""

        if not context or context == "NO_AUTHORIZED_CONTEXT_FOUND":
            return (
                "I could not find sufficient authorized evidence in the available TechNova Solutions demo sources to answer this question. "
                "Please refine the question, upload relevant documents, or contact the appropriate department administrator."
            )

        # Extract source names from context lines like [Source: ...]
        sources = re.findall(r"\[Source:([^\]|]+)", context)
        unique_sources = []
        for s in sources:
            s = s.strip()
            if s and s not in unique_sources:
                unique_sources.append(s)

        # Grab a few context snippets
        snippets = []
        for block in re.split(r"\n---\n", context):
            block = block.strip()
            if not block:
                continue
            # remove source header
            lines = [ln for ln in block.splitlines() if not ln.startswith("[Source:")]
            text = " ".join(lines).strip()
            if text:
                snippets.append(text[:280])
            if len(snippets) >= 4:
                break

        answer_lines = [
            f"Based on authorized TechNova Solutions demonstration sources, here is the best grounded answer for: '{question}'.",
            "",
            "Key findings:",
        ]
        for i, snip in enumerate(snippets, 1):
            answer_lines.append(f"{i}. {snip}")

        if unique_sources:
            answer_lines.append("")
            answer_lines.append("Sources consulted: " + ", ".join(unique_sources[:6]) + ".")

        answer_lines.append("")
        answer_lines.append(
            "Note: This response was generated in mock/demo mode using retrieved synthetic enterprise data. "
            "Configure LLM_PROVIDER=claude with approved credentials for Claude-generated responses."
        )
        return "\n".join(answer_lines)
