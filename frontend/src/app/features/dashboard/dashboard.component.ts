import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { RouterLink } from '@angular/router';
import { environment } from '../../../environments/environment';

@Component({
  standalone: true,
  imports: [CommonModule, RouterLink],
  styles: [`
    .grid { display:grid; grid-template-columns: repeat(4,1fr); gap:16px; margin-bottom:20px; }
    .stat { background:#fff; border:1px solid var(--ekf-border); border-radius:14px; padding:18px; }
    .k { font-size:12px; color:var(--ekf-muted); } .v { font-size:28px; font-weight:700; margin-top:6px; }
    .card { background:#fff; border:1px solid var(--ekf-border); border-radius:14px; padding:18px; margin-bottom:16px; }
    .actions a { display:inline-block; margin:6px 8px 0 0; padding:10px 14px; background:#0b5fff; color:#fff; text-decoration:none; border-radius:10px; font-size:14px; }
    @media (max-width:900px){ .grid{grid-template-columns:repeat(2,1fr);} }
  `],
  template: `
  <h2 style="margin:0 0 6px">Enterprise Knowledge Dashboard</h2>
  <div style="color:var(--ekf-muted); margin-bottom:18px">Unified view of TechNova Solutions synthetic knowledge sources.</div>
  <div class="grid">
    <div class="stat"><div class="k">Documents</div><div class="v">{{stats.documents}}</div></div>
    <div class="stat"><div class="k">Searches</div><div class="v">{{stats.searches}}</div></div>
    <div class="stat"><div class="k">Knowledge Sources</div><div class="v">5+</div></div>
    <div class="stat"><div class="k">Mode</div><div class="v" style="font-size:20px">Demo</div></div>
  </div>
  <div class="card actions">
    <h3 style="margin-top:0">Quick actions</h3>
    <a routerLink="/assistant">Ask AI Assistant</a>
    <a routerLink="/documents">Manage Documents</a>
    <a routerLink="/knowledge-graph">Explore Graph</a>
  </div>
  <div class="card">
    <h3 style="margin-top:0">What this platform does</h3>
    <ul style="line-height:1.8; color:#334155">
      <li>Retrieves answers from enterprise documents, conversations, org data, and IT knowledge.</li>
      <li>Provides citations and flags insufficient evidence or conflicts.</li>
      <li>Uses permission-aware retrieval and auditable backend APIs.</li>
      <li>Supports MCP tools and knowledge graph expansion in later phases.</li>
    </ul>
  </div>`
})
export class DashboardComponent implements OnInit {
  stats = { documents: 0, searches: 0 };
  constructor(private http: HttpClient) {}
  ngOnInit() {
    this.http.get<any[]>(`${environment.apiBaseUrl}/documents`).subscribe({ next: d => this.stats.documents = d.length, error: () => {} });
    this.http.get<any[]>(`${environment.apiBaseUrl}/chat/history`).subscribe({ next: h => this.stats.searches = h.length, error: () => {} });
  }
}
