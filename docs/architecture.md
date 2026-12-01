# System Architecture - Enterprise Knowledge Fabric

> DEMONSTRATION DATA ONLY - TechNova Solutions synthetic dataset.

## Overview

Enterprise Knowledge Fabric is a modular full-stack system:
- Angular frontend for enterprise UX
- Spring Boot backend for auth, RBAC, business APIs, audit
- FastAPI AI service for ingestion, embeddings, retrieval, RAG, LLM orchestration
- MCP server for standardized enterprise tool access
- PostgreSQL for authoritative metadata, ChromaDB for vectors, Neo4j for graph relationships

## Component Diagram

```mermaid
flowchart LR
  U[User Browser] --> NG[Angular Frontend]
  NG -->|REST + JWT| SB[Spring Boot Backend]
  SB --> PG[(PostgreSQL)]
  SB --> FS[(File Storage)]
  SB -->|Internal REST| AI[FastAPI AI Service]
  AI --> CH[(ChromaDB)]
  AI --> PG
  AI --> N4[(Neo4j)]
  AI --> MCP[MCP Server]
  AI --> LLM[Claude / Mock Provider]
  MCP --> PG
  MCP --> CH
```

## RAG Flow

1. User asks question in Angular.
2. Spring Boot authenticates/authorizes and forwards query with user context.
3. AI service embeds query and retrieves permission-filtered chunks from Chroma.
4. AI service optionally queries MCP tools / graph / structured sources.
5. Prompt builder assembles grounded context with citations and conflict notes.
6. LLM provider (Claude or mock) generates answer.
7. AI service returns answer, citations, recommendations, insufficient-evidence/conflict flags.
8. Spring Boot stores audit/history and returns response to UI.

## Security Model

- JWT authentication, role-based authorization (ADMIN, EMPLOYEE).
- Document-level metadata and permission-aware retrieval.
- Internal service token for backend->AI service calls.
- Secrets via environment variables; no keys in frontend.
- Prompt-injection mitigation: retrieved content treated as untrusted data; grounded prompt; insufficient-evidence fallback.

## Demo Mode

Default `LLM_PROVIDER=mock` allows full local demo without external Claude credentials. Claude provider is configurable via env vars.
