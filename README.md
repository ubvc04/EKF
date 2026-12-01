# Enterprise Knowledge Fabric (TechNova Solutions Demo)

> **DEMONSTRATION DATA ONLY.** This project uses synthetic TechNova Solutions data for an internal hackathon demo. It does **not** represent actual LTM policies, systems, employees, tickets, or conversations.

Enterprise Knowledge Fabric is a full-stack AI application that correlates enterprise documents, conversations, organizational data, and IT knowledge into grounded, actionable answers.

## Architecture

- **Frontend**: Angular + TypeScript (dashboard/chat/admin UI)
- **Backend**: Java 21 / Spring Boot (auth, RBAC, document management, audit, API gateway)
- **AI Service**: Python / FastAPI (ingestion, chunking, embeddings, RAG, Claude/mock LLM orchestration)
- **MCP Server**: Python MCP SDK (enterprise knowledge tools)
- **Datastores**: PostgreSQL (metadata), ChromaDB (vectors), Neo4j (knowledge graph, Phase 9)
- **LLM**: Anthropic Claude (configurable) with **mock/demo mode default**

See `docs/architecture.md` for diagrams and component details.

## Current Implementation Status (Phase 1 - In Progress)

Implemented/scaffolded:
- Workspace inspected; architecture and folder structure defined.
- Root config: `.gitignore`, `.env.example`, `docker-compose.yml`.
- `ai-service/`: FastAPI app, config, mock+Claude provider abstraction, fallback embeddings, in-memory/Chroma vector store fallback, ingestion, retrieval, RAG, conversation ingestion endpoint, smoke test (**passing**).
- `backend/`: Spring Boot app, JWT auth, RBAC roles, demo user seeding, document upload/index/reindex/delete APIs, chat proxy to AI service, chat history, H2 dev profile, Dockerfile (**compiles**).
- `frontend/`: Angular scaffold, routing, auth guard/interceptor, shell layout, login/dashboard/assistant/documents/history/admin pages, placeholder pages for conversations/org/IT/graph.
- `mcp-server/`: FastMCP skeleton with 8 enterprise tools reading synthetic data.
- `sample-data/`: generated synthetic TechNova dataset (35 docs, 20 conversations, 15 employees, 5 departments, 5 projects, 10 tickets).
- `docs/`: initial architecture/install/demo-guide skeletons.

Not yet fully completed (planned in Phases 2-11): full PostgreSQL migrations/Flyway, full ingestion OCR hardening, production Chroma persistence wiring, full conversation UI/API integration, Neo4j graph sync/visualization, full MCP client integration in AI orchestration, comprehensive tests, full Docker end-to-end verification, complete documentation set.

## Prerequisites

- Java 21+ (Java installed; Maven wrapper/binary needed - project includes downloaded Maven in `.tools/` during dev)
- Python 3.11+ (3.10 works for current smoke test; 3.11 recommended for full deps)
- Node.js 20+ and npm (required to build/run Angular frontend)
- Docker Desktop + Docker Compose (recommended for full stack)

## Quick Local Run (Dev, partial)

### 1. Configure env
```bash
cp .env.example .env
# keep LLM_PROVIDER=mock for demo without Claude credentials
```

### 2. AI Service (mock mode)
```bash
cd ai-service
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```
Health: `http://localhost:8000/api/health`

### 3. Backend
```bash
cd backend
..\.tools\apache-maven-3.9.9\bin\mvn.cmd spring-boot:run
```
Backend: `http://localhost:8080`  
Swagger: `http://localhost:8080/swagger-ui.html`  
H2 console (dev): `http://localhost:8080/h2-console` (JDBC URL `jdbc:h2:mem:ekf`)

Demo users:
- Admin: `admin@technova.demo` / `Admin@123`
- Employee: `employee@technova.demo` / `Employee@123`

### 4. Frontend (requires Node/npm)
```bash
cd frontend
npm install
npm start
```
UI: `http://localhost:4200`

### 5. MCP Server (optional skeleton)
```bash
cd mcp-server
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```

## Testing

### AI service smoke test (verified)
```bash
cd ai-service
.venv\Scripts\python -m pytest tests/test_smoke.py -q
```
> Note: in this environment, pytest had an internal plugin/cache issue; direct Python execution of the smoke test passed. The smoke test validates mock RAG ingestion+query flow.

### Backend compile (verified)
```bash
cd backend
..\.tools\apache-maven-3.9.9\bin\mvn.cmd -DskipTests compile
```

## Claude Configuration

Default: `LLM_PROVIDER=mock` (no external API key required).

To enable Claude:
```env
LLM_PROVIDER=claude
ANTHROPIC_API_KEY=your_approved_key
ANTHROPIC_MODEL=claude-sonnet-4-20250514
ANTHROPIC_BASE_URL=https://api.anthropic.com  # or approved endpoint
```
Do not put API keys in frontend code. Keep secrets in `.env`.

## Security Notes

- JWT auth + RBAC (ADMIN/EMPLOYEE) scaffolded.
- Retrieval is designed for permission filtering; enforce at backend and AI service.
- Treat documents/conversations as untrusted input; prompt-injection safeguards included in RAG prompt.
- Synthetic demo data clearly labeled.

## Documentation

- `docs/architecture.md`
- `docs/installation.md`
- `docs/demo-guide.md`
- `sample-data/README.md`
- `tests/test-cases/sample-questions.md`
