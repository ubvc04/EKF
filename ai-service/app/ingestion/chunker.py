from __future__ import annotations

import re
import hashlib
from typing import Any


def chunk_pages(pages: list[dict], *, chunk_size: int = 900, overlap: int = 150) -> list[dict]:
    chunks: list[dict] = []
    idx = 0
    for page in pages:
        text = (page.get("text") or "").strip()
        if not text:
            continue
        page_number = page.get("page_number")
        section = page.get("section") or f"Page {page_number or '?'}"
        # split by paragraphs/sentences-ish
        units = re.split(r"\n\s*\n|(?<=[\.\!\?])\s+", text)
        buf = ""
        for unit in units:
            unit = unit.strip()
            if not unit:
                continue
            if len(buf) + len(unit) + 1 <= chunk_size:
                buf = (buf + "\n" + unit).strip()
            else:
                if buf:
                    chunks.append(_mk_chunk(buf, page_number, section, idx))
                    idx += 1
                    # overlap
                    buf = buf[-overlap:] + "\n" + unit if overlap > 0 else unit
                else:
                    # very long unit
                    for part in _hard_split(unit, chunk_size, overlap):
                        chunks.append(_mk_chunk(part, page_number, section, idx))
                        idx += 1
                    buf = ""
        if buf.strip():
            chunks.append(_mk_chunk(buf.strip(), page_number, section, idx))
            idx += 1
    return chunks


def _hard_split(text: str, size: int, overlap: int) -> list[str]:
    parts = []
    i = 0
    while i < len(text):
        parts.append(text[i : i + size])
        i += max(1, size - overlap)
    return parts


def _mk_chunk(text: str, page_number: Any, section: str, idx: int) -> dict:
    norm = re.sub(r"\s+", " ", text).strip().lower()
    digest = hashlib.sha1(norm.encode("utf-8")).hexdigest()[:16]
    return {
        "chunk_index": idx,
        "page_number": page_number,
        "section": section,
        "text": text.strip(),
        "content_hash": digest,
    }
