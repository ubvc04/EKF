"""Enterprise Knowledge Fabric MCP Server (Demo/Synthetic).
Exposes approved enterprise knowledge tools using the official Python MCP SDK.
All data is synthetic TechNova Solutions demonstration data.
"""
from __future__ import annotations

import json
import os
from typing import Any

from mcp.server.fastmcp import FastMCP

DEMO_LABEL = "DEMONSTRATION DATA - TechNova Solutions (synthetic)"

mcp = FastMCP("ekf-mcp-server")


def _load_json(rel_path: str) -> Any:
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "sample-data"))
    path = os.path.join(base, rel_path)
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _authorize(context: dict[str, Any] | None, required_role: str | None = None) -> bool:
    # Demo authz: in production this must validate signed service/user context.
    if not context:
        return True  # demo mode permissive; real mode should deny
    role = str(context.get("role", "EMPLOYEE")).upper()
    if required_role and role != required_role and role != "ADMIN":
        return False
    return True


@mcp.tool()
def search_enterprise_documents(query: str, department: str = "", limit: int = 5) -> dict:
    """Search synthetic enterprise documents by keyword. Returns demo metadata/snippets."""
    docs = _load_json("documents/index.json") or []
    q = query.lower()
    results = []
    for d in docs:
        text = (d.get("title", "") + " " + d.get("summary", "") + " " + d.get("department", "")).lower()
        if q in text and (not department or d.get("department", "").lower() == department.lower()):
            results.append(d)
        if len(results) >= limit:
            break
    return {"synthetic_data_notice": DEMO_LABEL, "results": results}


@mcp.tool()
def search_internal_conversations(query: str, department: str = "", limit: int = 5) -> dict:
    """Search synthetic internal conversations. Informal source, not official policy."""
    convs = _load_json("conversations/conversations.json") or []
    q = query.lower()
    results = []
    for c in convs:
        blob = json.dumps(c).lower()
        if q in blob and (not department or c.get("department", "").lower() == department.lower()):
            results.append({"id": c.get("id"), "title": c.get("title"), "department": c.get("department"), "participants": c.get("participants"), "source_type": "conversation"})
        if len(results) >= limit:
            break
    return {"synthetic_data_notice": DEMO_LABEL, "source_type": "informal_conversation", "results": results}


@mcp.tool()
def get_employee_department(employee_email: str) -> dict:
    """Lookup synthetic employee department by email."""
    employees = _load_json("organization/employees.json") or []
    for e in employees:
        if e.get("email", "").lower() == employee_email.lower():
            return {"synthetic_data_notice": DEMO_LABEL, "employee": e}
    return {"synthetic_data_notice": DEMO_LABEL, "error": "Employee not found"}


@mcp.tool()
def get_department_information(department_name: str) -> dict:
    """Get synthetic department information."""
    depts = _load_json("organization/departments.json") or []
    for d in depts:
        if d.get("name", "").lower() == department_name.lower():
            return {"synthetic_data_notice": DEMO_LABEL, "department": d}
    return {"synthetic_data_notice": DEMO_LABEL, "error": "Department not found"}


@mcp.tool()
def search_it_knowledge(query: str, limit: int = 5) -> dict:
    """Search synthetic IT troubleshooting knowledge."""
    docs = _load_json("documents/index.json") or []
    q = query.lower()
    results = [d for d in docs if d.get("source_type") in ("it_guide", "it") and q in (d.get("title", "") + " " + d.get("summary", "")).lower()][:limit]
    return {"synthetic_data_notice": DEMO_LABEL, "results": results}


@mcp.tool()
def get_project_information(project_name: str) -> dict:
    """Get synthetic project information."""
    projects = _load_json("organization/projects.json") or []
    for p in projects:
        if project_name.lower() in p.get("name", "").lower():
            return {"synthetic_data_notice": DEMO_LABEL, "project": p}
    return {"synthetic_data_notice": DEMO_LABEL, "error": "Project not found"}


@mcp.tool()
def get_support_team(application_or_issue: str) -> dict:
    """Get synthetic support team for an application or issue type."""
    teams = _load_json("organization/support_teams.json") or []
    q = application_or_issue.lower()
    for t in teams:
        if q in " ".join(t.get("handles", [])).lower() or q in t.get("name", "").lower():
            return {"synthetic_data_notice": DEMO_LABEL, "team": t}
    return {"synthetic_data_notice": DEMO_LABEL, "team": {"name": "IT Helpdesk", "contact": "helpdesk@technova.demo", "note": "Default synthetic routing"}}


@mcp.tool()
def lookup_demo_it_ticket(ticket_id: str = "", employee_email: str = "") -> dict:
    """Lookup synthetic IT support ticket by ticket ID or employee email. Demo only."""
    tickets = _load_json("tickets/it_tickets.json") or []
    for t in tickets:
        if ticket_id and t.get("ticket_id", "").lower() == ticket_id.lower():
            return {"synthetic_data_notice": DEMO_LABEL, "ticket": t}
        if employee_email and t.get("requester_email", "").lower() == employee_email.lower():
            return {"synthetic_data_notice": DEMO_LABEL, "ticket": t}
    return {"synthetic_data_notice": DEMO_LABEL, "error": "Ticket not found"}


if __name__ == "__main__":
    mcp.run(transport=os.getenv("MCP_TRANSPORT", "stdio"))
