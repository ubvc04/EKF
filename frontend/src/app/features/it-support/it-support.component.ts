import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';

@Component({ standalone: true, imports: [CommonModule], styles:[`
  .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;margin-bottom:16px;}
  table{width:100%;border-collapse:collapse;font-size:13px} th,td{padding:8px;border-bottom:1px solid #eef2f7;text-align:left}
  .badge{padding:2px 8px;border-radius:999px;font-size:12px;background:#e2e8f0}.Open{background:#fee2e2;color:#991b1b}.Resolved{background:#dcfce7;color:#166534}
`], template: `
  <h2 style="margin:0 0 6px">IT Support Knowledge</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">Troubleshooting guides, support teams, and synthetic demo tickets.</div>
  <div class="card"><h3 style="margin-top:0">Support Tickets (Synthetic Demo)</h3>
    <table><thead><tr><th>ID</th><th>Title</th><th>Requester</th><th>Team</th><th>Status</th><th>Priority</th></tr></thead>
    <tbody><tr *ngFor="let t of tickets"><td>{{t.ticketId}}</td><td>{{t.title}}</td><td>{{t.requesterName}}</td><td>{{t.assignedTeam}}</td><td><span class="badge" [ngClass]="t.status">{{t.status}}</span></td><td>{{t.priority}}</td></tr></tbody></table>
  </div>
  <div class="card"><h3 style="margin-top:0">Knowledge Areas</h3>
    <ul style="line-height:1.8"><li><strong>VPN Access</strong> — Network Support (network-support@technova.demo). Check credentials, MFA, client version; escalate via ticket.</li>
    <li><strong>Password Reset</strong> — IT Helpdesk (helpdesk@technova.demo). Self-service reset first; identity verification required.</li>
    <li><strong>Security Incidents</strong> — Security Operations (secops@technova.demo). Report phishing immediately.</li></ul>
  </div>
` })
export class ItSupportComponent implements OnInit {
  tickets: any[] = [];
  constructor(private http: HttpClient) {}
  ngOnInit() { this.http.get<any[]>(`${environment.apiBaseUrl}/org/tickets`).subscribe({ next: r => this.tickets = r, error: () => {} }); }
}
