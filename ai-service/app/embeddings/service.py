from __future__ import annotations

import hashlib
import logging
from typing import Iterable

import numpy as np

from app.core.config import settings

logger = logging.getLogger(__name__)


class EmbeddingService:
    def __init__(self) -> None:
        self.model_name = settings.embedding_model
        self.device = settings.embedding_device
        self._model = None
        self._dimension = 384

    def _load_model(self):
        if self._model is not None:
            return self._model
        try:
            from sentence_transformers import SentenceTransformer  # type: ignore

            model_name = self.model_name.replace("sentence-transformers/", "")
            logger.info("Loading embedding model %s", model_name)
            self._model = SentenceTransformer(model_name, device=self.device)
            self._dimension = self._model.get_sentence_embedding_dimension()
        except Exception as e:
            logger.warning("SentenceTransformer unavailable, using deterministic fallback embeddings: %s", e)
            self._model = "fallback"
        return self._model

    @property
    def dimension(self) -> int:
        self._load_model()
        return self._dimension

    def _fallback_embed(self, text: str) -> list[float]:
        # Deterministic lightweight embedding for local dev/tests when model unavailable.
        vec = np.zeros(self._dimension, dtype=np.float32)
        tokens = [t.lower() for t in text.split()]
        if not tokens:
            return vec.tolist()
        for tok in tokens:
            h = hashlib.sha256(tok.encode("utf-8")).digest()
            for i in range(0, len(h), 2):
                idx = int.from_bytes(h[i : i + 2], "little") % self._dimension
                vec[idx] += 1.0
        norm = np.linalg.norm(vec)
        if norm > 0:
            vec /= norm
        return vec.tolist()

    def embed_texts(self, texts: Iterable[str]) -> list[list[float]]:
        model = self._load_model()
        items = [t if isinstance(t, str) else str(t) for t in texts]
        if not items:
            return []
        if model == "fallback":
            return [self._fallback_embed(t) for t in items]
        embeddings = model.encode(items, normalize_embeddings=True, show_progress_bar=False)
        return [e.tolist() if hasattr(e, "tolist") else list(e) for e in embeddings]

    def embed_query(self, text: str) -> list[float]:
        return self.embed_texts([text])[0]
