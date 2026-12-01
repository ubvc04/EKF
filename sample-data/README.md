# TechNova Solutions Synthetic Demo Data

**DEMONSTRATION DATA ONLY.** All files in this directory are synthetic and fictional, created for the Enterprise Knowledge Fabric hackathon demo. They do **not** represent actual LTM policies, employees, systems, tickets, or conversations.

## Contents

- `documents/` - Synthetic enterprise documents (HR, IT, Security, Projects, Handbook). Text/PDF-ready source content.
- `conversations/` - Synthetic internal conversation logs (JSON).
- `organization/` - Employees, departments, projects, teams, support teams.
- `tickets/` - Synthetic IT support tickets.
- `scripts/` - Generation and loading scripts.

## Regeneration

```bash
python sample-data/scripts/generate_demo_data.py
```

## Loading

- PostgreSQL: `python sample-data/scripts/load_postgres.py` (after DB is up)
- Chroma/AI ingestion: use backend upload APIs or AI service ingestion scripts
- Neo4j: `python sample-data/scripts/load_neo4j.py` (Phase 9)
