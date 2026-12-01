# MCP Integration

## MCP Server
`mcp-server/src/main.py` implements an MCP server using the official Python MCP SDK (`FastMCP`). It exposes synthetic enterprise tools:

- `search_enterprise_documents`
- `search_internal_conversations`
- `get_employee_department`
- `get_department_information`
- `search_it_knowledge`
- `get_project_information`
- `get_support_team`
- `lookup_demo_it_ticket`

All tools return synthetic TechNova Solutions demo data with `synthetic_data_notice`.

## AI Integration
The AI service uses cross-source enrichment (`app/services/cross_source.py`) to incorporate structured org/ticket/project/support-team data into RAG context. This mirrors MCP tool outputs and can be wired to live MCP client calls. For demo reliability, enrichment reads authorized synthetic data sources; in production, configure MCP transport and route tool calls through MCP client with user authorization context.

## Run MCP Server
```bash
cd mcp-server
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/main.py
```
Configure transport via `MCP_TRANSPORT` (`stdio` default; `sse` supported by FastMCP).
