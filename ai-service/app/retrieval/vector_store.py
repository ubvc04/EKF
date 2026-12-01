from __future__ import annotations

import logging
import math
from typing import Any

from app.core.config import settings

logger = logging.getLogger(__name__)


class InMemoryVectorStore:
    def __init__(self) -> None:
        self._items: dict[str, dict[str, Any]] = {}

    def upsert(self, ids: list[str], embeddings: list[list[float]], documents: list[str], metadatas: list[dict[str, Any]]):
        for i, emb, doc, meta in zip(ids, embeddings, documents, metadatas):
            self._items[i] = {"id": i, "embedding": emb, "document": doc, "metadata": meta}

    def delete_by_document_id(self, document_id: str) -> int:
        to_delete = [k for k, v in self._items.items() if v["metadata"].get("document_id") == document_id]
        for k in to_delete:
            del self._items[k]
        return len(to_delete)

    def query(self, query_embedding: list[float], top_k: int = 8, where: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        def matches(meta: dict[str, Any]) -> bool:
            if not where:
                return True
            for k, v in where.items():
                if isinstance(v, dict) and "$in" in v:
                    allowed = v["$in"]
                    val = meta.get(k)
                    if isinstance(val, list):
                        if not any(x in allowed for x in val):
                            return False
                    elif val not in allowed:
                        return False
                elif isinstance(v, dict) and "$contains" in v:
                    val = meta.get(k)
                    if isinstance(val, list):
                        if v["$contains"] not in val:
                            return False
                    else:
                        return False
                else:
                    if meta.get(k) != v:
                        return False
            return True

        q = np_array(query_embedding)
        scored = []
        for item in self._items.values():
            meta = item["metadata"]
            if not matches(meta):
                continue
            emb = np_array(item["embedding"])
            score = cosine_similarity(q, emb)
            scored.append({
                "id": item["id"],
                "document": item["document"],
                "metadata": meta,
                "score": float(score),
            })
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored[:top_k]

    def count(self) -> int:
        return len(self._items)


def np_array(v):
    try:
        import numpy as np
        return np.array(v, dtype=np.float32)
    except Exception:
        return v


def cosine_similarity(a, b) -> float:
    try:
        import numpy as np
        denom = (np.linalg.norm(a) * np.linalg.norm(b))
        if denom == 0:
            return 0.0
        return float(np.dot(a, b) / denom)
    except Exception:
        # pure python fallback
        dot = sum(x * y for x, y in zip(a, b))
        na = math.sqrt(sum(x * x for x in a))
        nb = math.sqrt(sum(y * y for y in b))
        if na == 0 or nb == 0:
            return 0.0
        return dot / (na * nb)


class ChromaVectorStore:
    def __init__(self) -> None:
        self._client = None
        self._collection = None

    def _get_collection(self):
        if self._collection is not None:
            return self._collection
        import chromadb

        self._client = chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
        self._collection = self._client.get_or_create_collection(
            name=settings.chroma_collection,
            metadata={"hnsw:space": "cosine"},
        )
        return self._collection

    def upsert(self, ids: list[str], embeddings: list[list[float]], documents: list[str], metadatas: list[dict[str, Any]]):
        col = self._get_collection()
        col.upsert(ids=ids, embeddings=embeddings, documents=documents, metadatas=metadatas)

    def delete_by_document_id(self, document_id: str) -> int:
        col = self._get_collection()
        # Chroma where filter
        existing = col.get(where={"document_id": document_id})
        ids = existing.get("ids", []) if existing else []
        if ids:
            col.delete(ids=ids)
        return len(ids)

    def query(self, query_embedding: list[float], top_k: int = 8, where: dict[str, Any] | None = None) -> list[dict[str, Any]]:
        col = self._get_collection()
        kwargs: dict[str, Any] = {
            "query_embeddings": [query_embedding],
            "n_results": top_k,
            "include": ["documents", "metadatas", "distances"],
        }
        if where:
            kwargs["where"] = where
        res = col.query(**kwargs)
        out = []
        ids = (res.get("ids") or [[]])[0]
        docs = (res.get("documents") or [[]])[0]
        metas = (res.get("metadatas") or [[]])[0]
        dists = (res.get("distances") or [[]])[0]
        for i, doc, meta, dist in zip(ids, docs, metas, dists):
            # cosine distance -> similarity
            score = 1 - float(dist) if dist is not None else 0.0
            out.append({"id": i, "document": doc, "metadata": meta or {}, "score": score})
        return out

    def count(self) -> int:
        try:
            return self._get_collection().count()
        except Exception:
            return 0


class VectorStore:
    def __init__(self) -> None:
        self._chroma = ChromaVectorStore()
        self._memory = InMemoryVectorStore()
        self._use_memory = False

    def _fallback_to_memory(self, err: Exception):
        if not self._use_memory:
            logger.warning("ChromaDB unavailable, falling back to in-memory vector store: %s", err)
        self._use_memory = True

    @property
    def backend_name(self) -> str:
        return "memory" if self._use_memory else "chroma"

    def upsert(self, ids, embeddings, documents, metadatas):
        if self._use_memory:
            return self._memory.upsert(ids, embeddings, documents, metadatas)
        try:
            return self._chroma.upsert(ids, embeddings, documents, metadatas)
        except Exception as e:
            self._fallback_to_memory(e)
            return self._memory.upsert(ids, embeddings, documents, metadatas)

    def delete_by_document_id(self, document_id: str) -> int:
        if self._use_memory:
            return self._memory.delete_by_document_id(document_id)
        try:
            return self._chroma.delete_by_document_id(document_id)
        except Exception as e:
            self._fallback_to_memory(e)
            return self._memory.delete_by_document_id(document_id)

    def query(self, query_embedding, top_k: int = 8, where: dict[str, Any] | None = None):
        if self._use_memory:
            return self._memory.query(query_embedding, top_k=top_k, where=where)
        try:
            return self._chroma.query(query_embedding, top_k=top_k, where=where)
        except Exception as e:
            self._fallback_to_memory(e)
            return self._memory.query(query_embedding, top_k=top_k, where=where)

    def count(self) -> int:
        if self._use_memory:
            return self._memory.count()
        try:
            return self._chroma.count()
        except Exception:
            return self._memory.count()
