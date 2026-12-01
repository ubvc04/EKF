from __future__ import annotations

import logging
from typing import Any

from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.core.config import settings

logger = logging.getLogger(__name__)


class RetrievalService:
    def __init__(self, embeddings: EmbeddingService, vector_store: VectorStore) -> None:
        self.embeddings = embeddings
        self.vector_store = vector_store

    def search(
        self,
        query: str,
        *,
        top_k: int | None = None,
        user_role: str = "EMPLOYEE",
        user_department: str | None = None,
        source_types: list[str] | None = None,
    ) -> list[dict[str, Any]]:
        k = top_k or settings.retrieval_top_k
        q_emb = self.embeddings.embed_query(query)
        # Overfetch then filter for permission/metadata flexibility
        raw = self.vector_store.query(q_emb, top_k=max(k * 3, 20))

        results = []
        seen_hashes = set()
        for item in raw:
            meta = item.get("metadata", {}) or {}
            if not self._is_authorized(meta, user_role, user_department):
                continue
            if source_types and meta.get("source_type") not in source_types:
                continue
            score = float(item.get("score", 0.0))
            if score < settings.retrieval_score_threshold:
                continue
            content_hash = meta.get("content_hash")
            if content_hash and content_hash in seen_hashes:
                continue
            if content_hash:
                seen_hashes.add(content_hash)
            results.append(item)
            if len(results) >= k:
                break

        return results

    @staticmethod
    def _is_authorized(meta: dict[str, Any], user_role: str, user_department: str | None) -> bool:
        roles_csv = meta.get("access_roles_csv") or "EMPLOYEE,ADMIN"
        depts_csv = meta.get("access_departments_csv") or ""
        allowed_roles = [r.strip().upper() for r in roles_csv.split(",") if r.strip()]
        allowed_depts = [d.strip() for d in depts_csv.split(",") if d.strip()]

        role_ok = user_role.upper() in allowed_roles or "ADMIN" == user_role.upper()
        if not role_ok:
            return False
        # If access_departments specified, user must be in one of them (admins bypass)
        if allowed_depts and user_role.upper() != "ADMIN":
            if not user_department or user_department not in allowed_depts:
                return False
        return True
