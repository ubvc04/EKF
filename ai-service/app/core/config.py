from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "EKF AI Service"
    app_env: str = Field(default="dev", alias="APP_ENV")
    demo_mode: bool = Field(default=True, alias="DEMO_MODE")
    synthetic_data_label: str = Field(
        default="DEMONSTRATION DATA - TechNova Solutions (synthetic)",
        alias="SYNTHETIC_DATA_LABEL",
    )

    # Database
    postgres_host: str = Field(default="localhost", alias="POSTGRES_HOST")
    postgres_port: int = Field(default=5432, alias="POSTGRES_PORT")
    postgres_db: str = Field(default="ekf", alias="POSTGRES_DB")
    postgres_user: str = Field(default="ekf_user", alias="POSTGRES_USER")
    postgres_password: str = Field(default="change_me_postgres", alias="POSTGRES_PASSWORD")

    # Chroma
    chroma_host: str = Field(default="localhost", alias="CHROMA_HOST")
    chroma_port: int = Field(default=8100, alias="CHROMA_PORT")
    chroma_collection: str = Field(default="ekf_chunks", alias="CHROMA_COLLECTION")

    # Embeddings / retrieval
    embedding_model: str = Field(default="sentence-transformers/all-MiniLM-L6-v2", alias="EMBEDDING_MODEL")
    embedding_device: str = Field(default="cpu", alias="EMBEDDING_DEVICE")
    retrieval_top_k: int = Field(default=8, alias="RETRIEVAL_TOP_K")
    retrieval_score_threshold: float = Field(default=0.2, alias="RETRIEVAL_SCORE_THRESHOLD")
    rerank_enabled: bool = Field(default=False, alias="RERANK_ENABLED")

    # LLM
    llm_provider: str = Field(default="mock", alias="LLM_PROVIDER")
    anthropic_api_key: str = Field(default="", alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(default="claude-sonnet-4-20250514", alias="ANTHROPIC_MODEL")
    anthropic_base_url: str = Field(default="", alias="ANTHROPIC_BASE_URL")
    anthropic_max_tokens: int = Field(default=1200, alias="ANTHROPIC_MAX_TOKENS")

    # OCR
    ocr_enabled: bool = Field(default=True, alias="OCR_ENABLED")
    tesseract_cmd: str = Field(default="", alias="TESSERACT_CMD")

    # Security / internal
    ai_service_internal_token: str = Field(default="change_me_internal_service_token", alias="AI_SERVICE_INTERNAL_TOKEN")

    # Neo4j
    neo4j_uri: str = Field(default="bolt://localhost:7687", alias="NEO4J_URI")
    neo4j_user: str = Field(default="neo4j", alias="NEO4J_USER")
    neo4j_password: str = Field(default="change_me_neo4j", alias="NEO4J_PASSWORD")
    neo4j_enabled: bool = Field(default=False, alias="NEO4J_ENABLED")

    # MCP
    mcp_server_url: str = Field(default="http://localhost:8001", alias="MCP_SERVER_URL")
    mcp_auth_token: str = Field(default="change_me_mcp_token", alias="MCP_AUTH_TOKEN")

    @property
    def postgres_dsn(self) -> str:
        return (
            f"postgresql+psycopg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


settings = Settings()
