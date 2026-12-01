from __future__ import annotations

import logging
from datetime import datetime, timezone

from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.models.schemas import IngestRequest, IngestResponse
from .extractors import extract_text
from .chunker import chunk_pages

logger = logging.getLogger(__name__)


class IngestionService:
    def __init__(self, embeddings: EmbeddingService, vector_store: VectorStore) -> None:
        self.embeddings = embeddings
        self.vector_store = vector_store

    def ingest_document(self, req: IngestRequest) -> IngestResponse:
        pages = extract_text(req.file_path)
        chunks = chunk_pages(pages)
        if not chunks:
            return IngestResponse(
                document_id=req.document_id,
                status="empty",
                chunks_indexed=0,
                message="No text extracted from document.",
            )

        # Remove existing chunks for same document (re-index)
        deleted = self.vector_store.delete_by_document_id(req.document_id)

        ids = []
        docs = []
        metas = []
        for c in chunks:
            chunk_id = f"{req.document_id}::chunk::{c['chunk_index']}"
            ids.append(chunk_id)
            docs.append(c["text"])
            metas.append({
                "chunk_id": chunk_id,
                "document_id": req.document_id,
                "document_name": req.document_name,
                "department": req.department,
                "source_type": req.source_type,
                "version": req.version,
                "page_number": c.get("page_number") or 0,
                "section": c.get("section") or "",
                "chunk_index": c.get("chunk_index", 0),
                "content_hash": c.get("content_hash", ""),
                "access_roles_csv": ",".join(req.access_roles or ["EMPLOYEE", "ADMIN"]),
                "access_departments_csv": ",".join(req.access_departments or []),
                "uploaded_at": datetime.now(timezone.utc).isoformat(),
            })

        embeddings = self.embeddings.embed_texts(docs)
        self.vector_store.upsert(ids=ids, embeddings=embeddings, documents=docs, metadatas=metas)
        logger.info("Indexed document %s: %s chunks (deleted old=%s)", req.document_id, len(ids), deleted)
        return IngestResponse(
            document_id=req.document_id,
            status="indexed",
            chunks_indexed=len(ids),
            message=f"Indexed {len(ids)} chunks. Removed {deleted} previous chunks.",
            metadata={"deleted_previous_chunks": deleted, "pages_extracted": len(pages)},
        )

    def delete_document(self, document_id: str) -> dict:
        deleted = self.vector_store.delete_by_document_id(document_id)
        return {"document_id": document_id, "deleted_chunks": deleted, "status": "deleted"}
