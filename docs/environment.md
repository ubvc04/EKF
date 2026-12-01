# Environment Configuration

Copy `.env.example` to `.env`. Never commit real secrets.

## Key Variables

| Variable | Purpose | Default |
|---|---|---|
| `LLM_PROVIDER` | `mock` or `claude` | `mock` |
| `ANTHROPIC_API_KEY` | Claude API key (only when `LLM_PROVIDER=claude`) | empty |
| `ANTHROPIC_MODEL` | Claude model | `claude-sonnet-4-20250514` |
| `BACKEND_JWT_SECRET` | JWT signing secret (>=32 chars) | change_me... |
| `AI_SERVICE_INTERNAL_TOKEN` | Backend->AI internal auth token | change_me... |
| `POSTGRES_*` | PostgreSQL connection | ekf/ekf_user/change_me |
| `CHROMA_HOST/PORT` | ChromaDB connection | chromadb/8000 |
| `EMBEDDING_MODEL` | Sentence Transformers model | sentence-transformers/all-MiniLM-L6-v2 |
| `NEO4J_*` | Neo4j connection (Phase 9) | neo4j/change_me_neo4j |

## Demo Mode
Default is demo mode with mock LLM and synthetic TechNova Solutions data. No external credentials required.
