from __future__ import annotations

import json
import logging
from pathlib import Path

from app.models.schemas import IngestRequest
from app.ingestion.service import IngestionService

logger = logging.getLogger(__name__)


def _sample_root() -> Path:
    here = Path(__file__).resolve()
    for p in [here.parents[4] / "sample-data", here.parents[3] / "sample-data", Path.cwd() / "sample-data"]:
        if p.exists():
            return p
    return Path("sample-data")


def load_demo_documents(ingestion: IngestionService) -> dict:
    root = _sample_root()
    docs_dir = root / "documents"
    if not docs_dir.exists():
        return {"loaded": 0, "skipped": 0, "reason": f"sample-data not found at {docs_dir}"}

    loaded = 0
    skipped = 0
    # index.json gives metadata
    index_path = docs_dir / "index.json"
    items = []
    if index_path.exists():
        items = json.loads(index_path.read_text(encoding="utf-8"))
    else:
        for p in docs_dir.rglob("*"):
            if p.is_file() and p.suffix.lower() in {".txt", ".pdf", ".docx", ".pptx", ".xlsx"}:
                items.append({"title": p.stem, "path": str(p.relative_to(root)), "department": "General", "source_type": "document"})

    for item in items:
        rel = item.get("path")
        if not rel:
            continue
        file_path = root / rel
        if not file_path.exists():
            skipped += 1
            continue
        doc_id = "demo-" + file_path.stem.lower().replace(" ", "-")
        try:
            ingestion.ingest_document(IngestRequest(
                document_id=doc_id,
                file_path=str(file_path),
                document_name=item.get("title") or file_path.stem,
                department=item.get("department") or "General",
                source_type=item.get("source_type") or "document",
                version="1.0",
                access_roles=["EMPLOYEE", "ADMIN"],
                access_departments=[],
            ))
            loaded += 1
        except Exception as e:
            logger.warning("Demo doc ingest failed for %s: %s", file_path, e)
            skipped += 1
    return {"loaded": loaded, "skipped": skipped}


def load_demo_conversations(vector_store, embedding_service) -> dict:
    from app.ingestion.chunker import chunk_pages
    from datetime import datetime, timezone
    root = _sample_root()
    conv_path = root / "conversations" / "conversations.json"
    if not conv_path.exists():
        return {"loaded": 0, "chunks": 0}
    convs = json.loads(conv_path.read_text(encoding="utf-8"))
    total_chunks = 0
    for conv in convs:
        conv_id = str(conv.get("id"))
        title = conv.get("title") or conv_id
        dept = conv.get("department", "General")
        lines = [f"Conversation: {title}", f"Department: {dept}", f"Participants: {', '.join(conv.get('participants', []))}"]
        for m in conv.get("messages", []):
            lines.append(f"{m.get('sender','Unknown')}: {m.get('content','')}")
        if conv.get("action_items"):
            lines.append("Action items: " + "; ".join(conv.get("action_items", [])))
        text = "\n".join(lines)
        chunks = chunk_pages([{"page_number": 1, "section": title, "text": text}], chunk_size=800, overlap=100)
        ids, docs, metas = [], [], []
        for c in chunks:
            chunk_id = f"{conv_id}::chunk::{c['chunk_index']}"
            ids.append(chunk_id); docs.append(c["text"])
            metas.append({
                "chunk_id": chunk_id, "document_id": conv_id, "document_name": title,
                "department": dept, "source_type": "conversation", "version": "1.0",
                "page_number": 1, "section": c.get("section") or title,
                "chunk_index": c.get("chunk_index", 0), "content_hash": c.get("content_hash", ""),
                "access_roles_csv": "EMPLOYEE,ADMIN", "access_departments_csv": "",
                "uploaded_at": datetime.now(timezone.utc).isoformat(),
            })
        if ids:
            vector_store.delete_by_document_id(conv_id)
            embs = embedding_service.embed_texts(docs)
            vector_store.upsert(ids, embs, docs, metas)
            total_chunks += len(ids)
    return {"loaded": len(convs), "chunks": total_chunks}
