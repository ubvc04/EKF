import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.embeddings.service import EmbeddingService
from app.retrieval.vector_store import VectorStore
from app.ingestion.service import IngestionService
from app.retrieval.service import RetrievalService
from app.rag.service import RAGService
from app.api.routes_health import router as health_router
from app.api.routes_ingest import router as ingest_router
from app.api.routes_query import router as query_router
from app.api.routes_conversations import router as conversations_router

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name, version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Shared services (simple singleton wiring for demo/dev)
embedding_service = EmbeddingService()
vector_store = VectorStore()
ingestion_service = IngestionService(embedding_service, vector_store)
retrieval_service = RetrievalService(embedding_service, vector_store)
rag_service = RAGService(retrieval_service)

app.include_router(health_router, prefix="/api")
app.include_router(ingest_router, prefix="/api")
app.include_router(query_router, prefix="/api")
app.include_router(conversations_router, prefix="/api")


@app.on_event("startup")
async def startup():
    logger.info("Starting %s (env=%s, llm=%s, demo=%s)", settings.app_name, settings.app_env, settings.llm_provider, settings.demo_mode)
    if settings.demo_mode:
        logger.info("Synthetic demo data mode enabled: %s", settings.synthetic_data_label)
        try:
            from app.services.demo_loader import load_demo_documents, load_demo_conversations
            doc_res = load_demo_documents(ingestion_service)
            conv_res = load_demo_conversations(vector_store, embedding_service)
            logger.info("Demo data loaded: docs=%s conversations=%s", doc_res, conv_res)
        except Exception as e:
            logger.warning("Demo data auto-load failed: %s", e)
