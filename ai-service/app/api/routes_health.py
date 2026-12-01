from datetime import datetime, timezone
from fastapi import APIRouter
from app.core.config import settings
from app.models.schemas import HealthResponse

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse(
        status="ok",
        service="ai-service",
        environment=settings.app_env,
        llm_provider=settings.llm_provider,
        demo_mode=settings.demo_mode,
        timestamp=datetime.now(timezone.utc),
    )
