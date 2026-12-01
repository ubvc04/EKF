from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

# Simple cross-source enricher using synthetic demo data files / backend-friendly lookups.
# In production, these would go through MCP tools or authorized services.

DEMO_LABEL = "DEMONSTRATION DATA - TechNova Solutions (synthetic)"


def _sample_data_root() -> Path:
    here = Path(__file__).resolve()
    for p in [here.parents[4] / "sample-data", here.parents[3] / "sample-data", Path.cwd() / "sample-data"]:
        if p.exists():
            return p
    return Path("sample-data")


def _load_json(rel: str) -> Any:
    p = _sample_data_root() / rel
    if not p.exists():
        return []
    return json.loads(p.read_text(encoding="utf-8"))


def enrich_query(query: str, user: dict[str, Any]) -> dict[str, Any]:
    q = query.lower()
    ctx: dict[str, Any] = {"synthetic_data_notice": DEMO_LABEL, "matches": []}

    # Tickets
    tickets = _load_json("tickets/it_tickets.json")
    ticket_matches = []
    for t in tickets:
        blob = " ".join([str(t.get(k, "")) for k in ["ticket_id","title","summary","application","assigned_team","status","requester_email","requester_name"]]).lower()
        if any(k in q for k in ["ticket", "tkt", "vpn", "password", "access"]) and any(tok in blob for tok in q.split() if len(tok) > 3):
            ticket_matches.append(t)
    # Also include tickets for current user
    user_email = str(user.get("email", "")).lower()
    for t in tickets:
        if user_email and str(t.get("requester_email", "")).lower() == user_email and t not in ticket_matches:
            if any(k in q for k in ["ticket", "vpn", "access", "issue", "support"]):
                ticket_matches.append(t)
    if ticket_matches:
        ctx["tickets"] = ticket_matches[:3]

    # Projects
    projects = _load_json("organization/projects.json")
    proj_matches = [p for p in projects if p.get("name", "").lower() in q or any(w in q for w in p.get("name", "").lower().split())]
    if any(k in q for k in ["project", "atlas", "novaportal", "sentinel", "pulse", "netsafe"]):
        for p in projects:
            if p not in proj_matches and any(tok in p.get("name", "").lower() for tok in q.split()):
                proj_matches.append(p)
    if proj_matches:
        ctx["projects"] = proj_matches[:3]

    # Departments/support teams
    teams = _load_json("organization/support_teams.json")
    team_matches = []
    for t in teams:
        handles = " ".join(t.get("handles", [])).lower()
        if any(h in q for h in t.get("handles", [])) or any(w in handles.split() for w in q.split() if len(w)>3):
            team_matches.append(t)
    if team_matches:
        ctx["support_teams"] = team_matches[:3]

    # Employee/department
    employees = _load_json("organization/employees.json")
    if user_email:
        for e in employees:
            if str(e.get("email", "")).lower() == user_email:
                ctx["current_employee"] = e
                break

    # Conversations (metadata only; full content is in vector store)
    convs = _load_json("conversations/conversations.json")
    conv_matches = []
    for c in convs:
        blob = json.dumps(c).lower()
        if any(tok in blob for tok in q.split() if len(tok) > 4):
            conv_matches.append({"id": c.get("id"), "title": c.get("title"), "department": c.get("department"), "participants": c.get("participants"), "action_items": c.get("action_items", [])})
        if len(conv_matches) >= 3:
            break
    if conv_matches:
        ctx["related_conversations"] = conv_matches

    return ctx


def context_to_text(ctx: dict[str, Any]) -> str:
    parts = []
    if ctx.get("current_employee"):
        e = ctx["current_employee"]
        parts.append(f"[Source:Employee Directory|type=org|dept={e.get('department','')}] Current user: {e.get('name')} ({e.get('email')}), Department: {e.get('department')}, Title: {e.get('title')}, Manager: {e.get('manager')}")
    for t in ctx.get("tickets", []):
        parts.append(f"[Source:IT Ticket {t.get('ticket_id')}|type=ticket|dept={t.get('department','')}] Ticket {t.get('ticket_id')}: {t.get('title')}. Status: {t.get('status')}. Priority: {t.get('priority')}. Assigned Team: {t.get('assigned_team')}. Application: {t.get('application')}. Requester: {t.get('requester_name')} ({t.get('requester_email')}). Summary: {t.get('summary')}")
    for p in ctx.get("projects", []):
        parts.append(f"[Source:Project {p.get('name')}|type=project|dept={p.get('department','')}] Project {p.get('name')} ({p.get('id')}), Owner: {p.get('owner')}, Team: {p.get('team')}, Status: {p.get('status')}. {p.get('description')}")
    for t in ctx.get("support_teams", []):
        parts.append(f"[Source:Support Team {t.get('name')}|type=org|dept={t.get('department','')}] Support Team: {t.get('name')}, Contact: {t.get('contact')}, Handles: {', '.join(t.get('handles', []))}")
    for c in ctx.get("related_conversations", []):
        parts.append(f"[Source:Conversation {c.get('id')}|type=conversation|dept={c.get('department','')}] Related conversation: {c.get('title')} ({c.get('id')}), Participants: {', '.join(c.get('participants', []))}. Action items: {', '.join(c.get('action_items', []))}")
    return "\n---\n".join(parts)
