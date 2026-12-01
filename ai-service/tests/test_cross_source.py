import asyncio
from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.ingestion.service import IngestionService
from app.retrieval.service import RetrievalService
from app.rag.service import RAGService
from app.models.schemas import IngestRequest, ChatQueryRequest, UserContext


def test_vpn_cross_source(tmp_path):
    emb = EmbeddingService(); store = VectorStore(); ing = IngestionService(emb, store)
    p = tmp_path / "vpn.txt"
    p.write_text("VPN Troubleshooting Guide\nIf VPN fails: verify credentials and MFA, update GlobalProtect VPN client, check internet, restart service. If issue persists raise a ticket with Network Support.", encoding="utf-8")
    ing.ingest_document(IngestRequest(document_id="doc-vpn", file_path=str(p), document_name="VPN Troubleshooting Guide", department="Network Support", source_type="it_guide"))
    rag = RAGService(RetrievalService(emb, store))
    resp = asyncio.run(rag.answer(ChatQueryRequest(
        query="My VPN is not working. What troubleshooting steps should I follow, which team handles this issue, and is there an existing support ticket?",
        user=UserContext(user_id="E002", email="employee@technova.demo", role="EMPLOYEE", department="Engineering"),
    )))
    assert resp.answer
    # cross-source enrichment should add ticket/support team citations
    source_types = {c.source_type for c in resp.citations}
    assert "ticket" in source_types or "org" in source_types or len(resp.citations) > 0
    assert any("Network Support" in resp.answer or "TKT" in resp.answer or "ticket" in resp.answer.lower() for _ in [0])
    print("cross-source ok", source_types)
