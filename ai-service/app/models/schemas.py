from __future__ import annotations

from datetime import datetime
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    service: str
    environment: str
    llm_provider: str
    demo_mode: bool
    timestamp: datetime


class DocumentMetadata(BaseModel):
    document_id: str
    document_name: str
    department: str = "General"
    source_type: str = "document"
    version: str = "1.0"
    access_roles: list[str] = Field(default_factory=lambda: ["EMPLOYEE", "ADMIN"])
    access_departments: list[str] = Field(default_factory=list)
    uploaded_at: Optional[datetime] = None
    file_type: Optional[str] = None
    path: Optional[str] = None


class ChunkMetadata(DocumentMetadata):
    chunk_id: str
    page_number: Optional[int] = None
    section: Optional[str] = None
    chunk_index: int = 0
    text: str


class IngestRequest(BaseModel):
    document_id: str
    file_path: str
    document_name: str
    department: str = "General"
    source_type: str = "document"
    version: str = "1.0"
    access_roles: list[str] = Field(default_factory=lambda: ["EMPLOYEE", "ADMIN"])
    access_departments: list[str] = Field(default_factory=list)
    uploaded_by: Optional[str] = None


class IngestResponse(BaseModel):
    document_id: str
    status: str
    chunks_indexed: int
    message: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class Citation(BaseModel):
    source_id: str
    source_name: str
    source_type: str
    department: Optional[str] = None
    page_number: Optional[int] = None
    section: Optional[str] = None
    snippet: str
    score: Optional[float] = None
    url: Optional[str] = None
    version: Optional[str] = None


class ChatMessage(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str


class UserContext(BaseModel):
    user_id: str
    email: Optional[str] = None
    role: str = "EMPLOYEE"
    department: Optional[str] = None
    permissions: list[str] = Field(default_factory=list)


class ChatQueryRequest(BaseModel):
    query: str
    conversation_id: Optional[str] = None
    history: list[ChatMessage] = Field(default_factory=list)
    user: UserContext
    top_k: int = 8
    include_conversations: bool = True
    include_documents: bool = True
    include_graph: bool = False
    include_mcp: bool = True


class ActionRecommendation(BaseModel):
    title: str
    description: str
    priority: Literal["low", "medium", "high"] = "medium"
    requires_confirmation: bool = False
    action_type: str = "recommendation"


class ChatQueryResponse(BaseModel):
    answer: str
    citations: list[Citation] = Field(default_factory=list)
    sources_used: list[str] = Field(default_factory=list)
    recommendations: list[ActionRecommendation] = Field(default_factory=list)
    insufficient_evidence: bool = False
    conflicts: list[str] = Field(default_factory=list)
    debug: dict[str, Any] = Field(default_factory=dict)
    synthetic_data_notice: Optional[str] = None


class ConversationIngestRequest(BaseModel):
    conversations: list[dict[str, Any]]
    source_name: str = "synthetic_conversations.json"


class ConversationIngestResponse(BaseModel):
    status: str
    conversations_indexed: int
    chunks_indexed: int
    message: str
