# Docker Deployment

## Files
- `docker-compose.yml` - Postgres, ChromaDB, Neo4j, backend, ai-service, mcp-server, frontend
- `backend/Dockerfile`, `ai-service/Dockerfile`, `mcp-server/Dockerfile` (add if needed), `frontend/Dockerfile`, `frontend/nginx.conf`

## Run
```bash
cp .env.example .env
docker compose up --build
```

## Ports (defaults)
- Frontend: http://localhost:4200
- Backend: http://localhost:8080
- AI Service: http://localhost:8000
- MCP Server: http://localhost:8001
- Postgres: localhost:5432
- Chroma: localhost:8100
- Neo4j: http://localhost:7474 / bolt://localhost:7687

## Notes
- Docker was not available in this dev environment; compose/Dockerfiles are scaffolded and should be validated in a Docker-enabled machine/CI.
- For production, replace default secrets, enable TLS, configure persistent volumes/backups, and restrict internal service exposure.
