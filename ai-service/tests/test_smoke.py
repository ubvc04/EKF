import asyncio
from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.ingestion.service import IngestionService
from app.retrieval.service import RetrievalService
from app.rag.service import RAGService
from app.models.schemas import IngestRequest, ChatQueryRequest, UserContext


def test_rag_smoke(tmp_path):
    # create a sample document
    p = tmp_path / "vpn.txt"
    p.write_text(
        "VPN Troubleshooting Guide\nIf VPN fails, verify credentials, update VPN client, check internet, and contact Network Support. "
        "Raise a ticket with Network Support if issue persists.",
        encoding="utf-8",
    )

    emb = EmbeddingService()
    store = VectorStore()
    ing = IngestionService(emb, store)
    res = ing.ingest_document(IngestRequest(
        document_id="doc-vpn-1",
        file_path=str(p),
        document_name="VPN Troubleshooting Guide",
        department="IT",
        source_type="it_guide",
    ))
    assert res.chunks_indexed > 0

    retrieval = RetrievalService(emb, store)
    rag = RAGService(retrieval)
    resp = asyncio.run(rag.answer(ChatQueryRequest(
        query="My VPN is not working, what should I do?",
        user=UserContext(user_id="u1", role="EMPLOYEE", department="Engineering"),
    )))
    assert resp.answer
    assert len(resp.citations) > 0
    assert resp.synthetic_data_notice
    print("OK", resp.insufficient_evidence, len(resp.citations))
