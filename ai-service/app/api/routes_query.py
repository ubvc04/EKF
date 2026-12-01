from fastapi import APIRouter, Depends, HTTPException
from app.core.security import verify_internal_token
from app.models.schemas import ChatQueryRequest, ChatQueryResponse
from app.rag.service import RAGService

router = APIRouter(dependencies=[Depends(verify_internal_token)])


def get_rag_service() -> RAGService:
    from app.main import rag_service
    return rag_service


@router.post("/query", response_model=ChatQueryResponse)
async def query(req: ChatQueryRequest, svc: RAGService = Depends(get_rag_service)):
    try:
        return await svc.answer(req)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Query failed: {type(e).__name__}: {e}")
