from fastapi import APIRouter, Depends, HTTPException
from app.core.security import verify_internal_token
from app.models.schemas import IngestRequest, IngestResponse
from app.ingestion.service import IngestionService

router = APIRouter(dependencies=[Depends(verify_internal_token)])


def get_ingestion_service() -> IngestionService:
    from app.main import ingestion_service
    return ingestion_service


@router.post("/ingest/document", response_model=IngestResponse)
async def ingest_document(req: IngestRequest, svc: IngestionService = Depends(get_ingestion_service)):
    try:
        return svc.ingest_document(req)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {type(e).__name__}: {e}")


@router.delete("/ingest/document/{document_id}")
async def delete_document(document_id: str, svc: IngestionService = Depends(get_ingestion_service)):
    return svc.delete_document(document_id)
