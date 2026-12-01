from fastapi import APIRouter, Depends
from app.core.security import verify_internal_token
from app.models.schemas import ConversationIngestRequest, ConversationIngestResponse
from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.ingestion.chunker import chunk_pages
from datetime import datetime, timezone

router = APIRouter(dependencies=[Depends(verify_internal_token)])


def get_services():
    from app.main import embedding_service, vector_store
    return embedding_service, vector_store


@router.post("/conversations/ingest", response_model=ConversationIngestResponse)
async def ingest_conversations(req: ConversationIngestRequest):
    embedding_service, vector_store = get_services()
    total_chunks = 0
    for conv in req.conversations:
        conv_id = str(conv.get("id") or conv.get("conversation_id") or f"conv-{total_chunks}")
        title = conv.get("title") or f"Conversation {conv_id}"
        dept = conv.get("department", "General")
        messages = conv.get("messages", [])
        text_lines = [f"Conversation: {title}", f"Department: {dept}", f"Participants: {', '.join(conv.get('participants', []))}"]
        for m in messages:
            sender = m.get("sender") or m.get("role") or "Unknown"
            content = m.get("content") or m.get("text") or ""
            text_lines.append(f"{sender}: {content}")
        if conv.get("action_items"):
            text_lines.append("Action items: " + "; ".join(conv.get("action_items", [])))
        full_text = "\n".join(text_lines)
        pages = [{"page_number": 1, "section": title, "text": full_text}]
        chunks = chunk_pages(pages, chunk_size=800, overlap=100)
        ids, docs, metas = [], [], []
        for c in chunks:
            chunk_id = f"{conv_id}::chunk::{c['chunk_index']}"
            ids.append(chunk_id)
            docs.append(c["text"])
            metas.append({
                "chunk_id": chunk_id,
                "document_id": conv_id,
                "document_name": title,
                "department": dept,
                "source_type": "conversation",
                "version": "1.0",
                "page_number": 1,
                "section": c.get("section") or title,
                "chunk_index": c.get("chunk_index", 0),
                "content_hash": c.get("content_hash", ""),
                "access_roles_csv": ",".join(conv.get("access_roles", ["EMPLOYEE", "ADMIN"])),
                "access_departments_csv": ",".join(conv.get("access_departments", [])),
                "uploaded_at": datetime.now(timezone.utc).isoformat(),
            })
        if ids:
            vector_store.delete_by_document_id(conv_id)
            embs = embedding_service.embed_texts(docs)
            vector_store.upsert(ids, embs, docs, metas)
            total_chunks += len(ids)
    return ConversationIngestResponse(
        status="indexed",
        conversations_indexed=len(req.conversations),
        chunks_indexed=total_chunks,
        message=f"Indexed {len(req.conversations)} conversations into {total_chunks} chunks.",
    )
