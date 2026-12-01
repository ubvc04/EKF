# RAG Workflow

## Pipeline
1. **Query**: User question + authenticated user context (role, department).
2. **Embedding**: Query embedded using Sentence Transformers (configurable; fallback available).
3. **Vector retrieval**: ChromaDB similarity search with overfetch.
4. **Permission filtering**: Chunks filtered by `access_roles_csv` and `access_departments_csv`.
5. **Cross-source enrichment**: Adds structured demo data (tickets, projects, support teams, employee directory, related conversations) from synthetic sources/MCP-ready tools.
6. **Prompt assembly**: Grounded prompt with context, citations, conflict notes, and strict instructions.
7. **LLM generation**: Claude provider or mock provider (default).
8. **Post-processing**: Citations, sources used, recommendations, insufficient-evidence/conflict flags, synthetic notice.

## Guardrails
- Answer only from authorized context.
- No invented policy/ticket/owner details.
- Conflicts called out explicitly.
- Informal conversations labeled separately from official docs.
- Retrieved content treated as untrusted (prompt-injection mitigation).
