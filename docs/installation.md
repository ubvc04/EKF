# Installation Guide

## Prerequisites
- Java 21+
- Maven 3.9+ (or use `.tools/apache-maven-3.9.9/bin/mvn.cmd` in dev workspace)
- Python 3.11+ recommended (3.10 minimum for current smoke path)
- Node.js 20+ / npm 10+ for Angular frontend
- Docker Desktop (recommended)

## Setup
1. Clone/copy project.
2. `cp .env.example .env` and review secrets/ports.
3. Start dependencies (Docker recommended): Postgres, ChromaDB, Neo4j.
4. Start AI service, backend, frontend.
5. Seed/load synthetic data.

## AI Service
```bash
cd ai-service
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Backend
```bash
cd backend
mvn spring-boot:run
# or ..\.tools\apache-maven-3.9.9\bin\mvn.cmd spring-boot:run
```

## Frontend
```bash
cd frontend
npm install
npm start
```

## Docker (target)
```bash
docker compose up --build
```
Note: full Docker end-to-end verification is part of Phase 11 hardening; service Dockerfiles are scaffolded.
