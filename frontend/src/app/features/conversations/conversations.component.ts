import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';

@Component({ standalone: true, imports: [CommonModule], styles:[`
  .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;margin-bottom:12px;}
  .meta{font-size:12px;color:var(--ekf-muted);margin-bottom:8px;} .msg{padding:8px 10px;background:#f8fafc;border-radius:8px;margin:6px 0;font-size:13px;}
`], template: `
  <h2 style="margin:0 0 6px">Conversation Explorer</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">Synthetic internal conversations ingested for cross-source retrieval. Informal conversations are not official policy.</div>
  <div *ngFor="let c of conversations" class="card">
    <div style="font-weight:600">{{c.title}} <span style="font-weight:400;color:#64748b">({{c.id}})</span></div>
    <div class="meta">{{c.department}} • {{c.supportTeam}} • Participants: {{c.participants}}</div>
    <div class="msg" *ngFor="let m of parseMessages(c.messagesJson)"><strong>{{m.sender}}:</strong> {{m.content}}</div>
    <div *ngIf="c.actionItems" style="font-size:12px;color:#0b5fff;margin-top:8px"><strong>Action items:</strong> {{c.actionItems}}</div>
  </div>
  <div *ngIf="!conversations.length" class="card">No conversations loaded. Ensure backend synthetic seeding ran.</div>
` })
export class ConversationsComponent implements OnInit {
  conversations: any[] = [];
  constructor(private http: HttpClient) {}
  ngOnInit() { this.http.get<any[]>(`${environment.apiBaseUrl}/conversations`).subscribe({ next: r => this.conversations = r, error: () => {} }); }
  parseMessages(json: string) { try { return JSON.parse(json || '[]'); } catch { return []; } }
}
