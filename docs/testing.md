# Testing

## Verified in this environment

### AI Service
- `tests/test_smoke.py` - RAG smoke test (mock LLM, fallback embeddings, in-memory vector store). **PASS** (direct Python run).
- `tests/test_cross_source.py` - VPN cross-source scenario returns ticket/org/project/conversation citations. **PASS** (direct Python run).

Run:
```bash
cd ai-service
$env:PYTHONPATH='.'; .\.venv\Scripts\python -c "from tests.test_smoke import test_rag_smoke; import tempfile, pathlib; test_rag_smoke(pathlib.Path(tempfile.mkdtemp())); print('ok')"
$env:PYTHONPATH='.'; .\.venv\Scripts\python -c "from tests.test_cross_source import test_vpn_cross_source; import tempfile, pathlib; test_vpn_cross_source(pathlib.Path(tempfile.mkdtemp())); print('ok')"
```

> Note: pytest had an internal plugin/cache error in this environment; direct Python execution validates the tests.

### Backend
- `EkfApplicationTests.contextLoads` with H2 test profile. **PASS**.
- Synthetic seeding verified during context load: 5 depts, 15 employees, 5 projects, 10 tickets, 20 conversations.

Run:
```bash
cd backend
..\.tools\apache-maven-3.9.9\bin\mvn.cmd -Dtest=EkfApplicationTests test
```

## Planned/expandable
- API integration tests (MockMvc), auth/permission tests, ingestion format tests, retrieval relevance evaluation, MCP tool tests, Angular unit/e2e tests, Docker smoke tests.
