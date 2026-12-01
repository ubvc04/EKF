import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({ standalone: true, imports: [CommonModule], template: `
  <h2 style="margin:0 0 6px">Knowledge Graph</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">Entity relationships across employees, departments, projects, policies, and tickets (Neo4j Phase 9).</div>
  <div style="background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;">
    <p>The knowledge graph models relationships such as:</p>
    <pre style="background:#f8fafc;padding:12px;border-radius:8px;overflow:auto">Employee -> Department
Employee -> Project
Employee -> Manager
Project -> Team
Application -> Support Team
Policy -> Department
Ticket -> Employee / Application / Support Team</pre>
    <p>Neo4j integration is planned in Phase 9. The UI will render an interactive graph (Cytoscape/D3) and allow filtering by entity type and department.</p>
  </div>` })
export class KnowledgeGraphComponent {}
