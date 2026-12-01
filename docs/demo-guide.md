# Hackathon Demo Guide

## Demo Narrative
TechNova Solutions employees ask natural-language questions. Enterprise Knowledge Fabric retrieves authorized evidence from documents, conversations, org data, and IT knowledge, then returns grounded answers with citations and recommendations.

## Setup
1. Start AI service (`LLM_PROVIDER=mock`).
2. Start backend (H2 dev mode works).
3. Start frontend.
4. Login as `admin@technova.demo / Admin@123`.
5. Upload or use preloaded synthetic documents.

## Suggested Demo Flow
1. **Login & Dashboard** - show synthetic-data banner and enterprise UI.
2. **AI Assistant** - ask VPN question:
   - "An employee cannot access the company VPN. What troubleshooting steps should they follow, which team handles this issue, and is there an existing support ticket?"
3. **Show citations** - VPN troubleshooting doc, conversation, ticket/support team info.
4. **Document Management** - upload a sample TXT/PDF and reindex.
5. **Search History** - show audit/history trail.
6. **Admin** - show role-based access.

## Cross-Source Examples
- HR policy + conversation: "What is the remote work policy and are there recent conversations about it?"
- Project + ownership: "Who owns Project Atlas and what security policies apply?"
- IT guide + support team: "How to reset password and which team handles it?"
- Security + procedure: "What MFA policy applies to VPN access?"

## Known Demo Constraints
- Default mode uses mock LLM for no-key local demo.
- Neo4j graph visualization and full MCP tool orchestration are being completed in later phases.
- All data is synthetic TechNova Solutions demonstration data.
