# Database Setup

## PostgreSQL
- Used as system of record for users, roles, departments, employees, projects, tickets, conversations, documents metadata, chat history, audit logs.
- Dev default in backend uses H2 in-memory for quick local run; docker profile uses PostgreSQL.
- JPA `ddl-auto=update` is enabled for dev scaffold; production should use Flyway migrations (`db/migration`).

## ChromaDB
- Vector store for document/conversation chunk embeddings and metadata.
- AI service falls back to in-memory vector store if Chroma is unavailable (demo/dev resilience).

## Neo4j (Phase 9)
- Knowledge graph for entity relationships (Employee-Department-Project-Ticket-Policy).
- Cypher constraints/seed in `knowledge-graph/cypher/`.
- Enable with `NEO4J_ENABLED=true` and valid Neo4j connection.

## Synthetic Data Seeding
Backend `SyntheticDataSeeder` loads synthetic JSON from `sample-data/` on startup (if tables empty). AI service `demo_loader` ingests sample documents/conversations into vector store on startup in demo mode.
