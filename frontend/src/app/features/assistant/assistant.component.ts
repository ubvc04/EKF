import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';

interface Citation { source_name: string; source_type: string; department?: string; page_number?: number; section?: string; snippet: string; score?: number; }
interface Recommendation { title: string; description: string; priority: string; action_type: string; }
interface ChatMsg { role: 'user'|'assistant'; content: string; citations?: Citation[]; recommendations?: Recommendation[]; sourcesUsed?: string[]; insufficient?: boolean; conflicts?: string[]; }

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule],
  styles: [`
    .page { display:grid; grid-template-columns: 1fr 340px; gap:20px; }
    .card { background:#fff; border:1px solid var(--ekf-border); border-radius:14px; padding:18px; }
    h2 { margin:0 0 6px; } .muted{color:var(--ekf-muted); font-size:13px;}
    .chat { height: 58vh; overflow:auto; padding:8px; background:#f8fafc; border-radius:12px; border:1px solid #edf2f7; margin:14px 0; }
    .msg { margin:10px 0; display:flex; } .msg.user{justify-content:flex-end;}
    .bubble { max-width:78%; padding:12px 14px; border-radius:12px; white-space:pre-wrap; font-size:14px; line-height:1.5; }
    .user .bubble { background:#0b5fff; color:#fff; } .assistant .bubble { background:#fff; border:1px solid #e5e7eb; }
    .meta { font-size:12px; color:var(--ekf-muted); margin-top:6px; }
    .row { display:flex; gap:10px; } textarea{flex:1; padding:12px; border:1px solid #d7dde5; border-radius:10px; resize:vertical; min-height:52px;}
    button{padding:0 18px; border:none; border-radius:10px; background:var(--ekf-primary); color:#fff; font-weight:600; cursor:pointer;}
    .suggestion { display:block; width:100%; text-align:left; padding:10px; margin-bottom:8px; border:1px solid #e5e7eb; background:#fff; border-radius:8px; cursor:pointer; font-size:13px; }
    .cite { border-top:1px solid #eef2f7; padding-top:8px; margin-top:8px; font-size:12px; color:#475569; }
    .rec { background:#f0f9ff; border:1px solid #bae6fd; padding:8px 10px; border-radius:8px; margin-top:8px; font-size:12px; }
    .conflict { background:#fff7ed; border:1px solid #fed7aa; padding:8px 10px; border-radius:8px; margin-top:8px; font-size:12px; color:#9a3412; }
    @media (max-width: 1000px){ .page{grid-template-columns:1fr;} .chat{height:50vh;} }
  `],
  template: `
  <div class="page">
    <div class="card">
      <h2>AI Knowledge Assistant</h2>
      <div class="muted">Ask questions across TechNova Solutions documents, conversations, org knowledge, and IT guides. Responses are grounded in authorized synthetic demo sources.</div>
      <div class="chat">
        <div *ngFor="let m of messages" class="msg" [ngClass]="m.role">
          <div class="bubble">
            <div>{{m.content}}</div>
            <div class="conflict" *ngIf="m.conflicts?.length"><strong>Conflicts:</strong><div *ngFor="let c of m.conflicts">• {{c}}</div></div>
            <div class="cite" *ngIf="m.citations?.length"><strong>Sources:</strong>
              <div *ngFor="let c of m.citations">• {{c.source_name}} ({{c.source_type}}<span *ngIf="c.page_number">, p.{{c.page_number}}</span><span *ngIf="c.section">, {{c.section}}</span>)</div>
            </div>
            <div class="rec" *ngFor="let r of m.recommendations"><strong>{{r.title}}</strong> — {{r.description}}</div>
            <div class="meta" *ngIf="m.insufficient">Insufficient evidence flagged.</div>
          </div>
        </div>
        <div *ngIf="loading" class="msg assistant"><div class="bubble">Searching authorized sources...</div></div>
      </div>
      <div class="row">
        <textarea [(ngModel)]="query" placeholder="Ask a question..." (keydown.ctrl.enter)="send()"></textarea>
        <button (click)="send()" [disabled]="loading || !query.trim()">Send</button>
      </div>
    </div>
    <div class="card">
      <h3 style="margin-top:0">Suggested questions</h3>
      <button class="suggestion" *ngFor="let s of suggestions" (click)="useSuggestion(s)">{{s}}</button>
      <h3>Source panel</h3>
      <div class="muted" *ngIf="!lastSources.length">Sources used by the latest answer appear here.</div>
      <div *ngFor="let s of lastSources" style="font-size:13px; padding:6px 0; border-bottom:1px solid #f1f5f9;">{{s}}</div>
    </div>
  </div>`
})
export class AssistantComponent {
  query = '';
  loading = false;
  messages: ChatMsg[] = [{ role: 'assistant', content: 'Hello! I am the TechNova Solutions Enterprise Knowledge Fabric assistant. I can answer questions using authorized synthetic demo documents, conversations, org data, and IT knowledge. Ask me anything.' }];
  lastSources: string[] = [];
  suggestions = [
    'An employee cannot access the company VPN. What troubleshooting steps should they follow, which team handles this issue, and is there an existing support ticket?',
    'What is the TechNova remote work policy and are there any recent employee conversations about it?',
    'Who owns Project Atlas and what security policies apply to it?',
    'How do I reset my password and which department should I contact if it fails?',
    'What are the steps for onboarding a new employee?'
  ];

  constructor(private http: HttpClient) {}

  useSuggestion(s: string) { this.query = s; this.send(); }

  send() {
    const q = this.query.trim();
    if (!q || this.loading) return;
    this.messages.push({ role: 'user', content: q });
    this.query = '';
    this.loading = true;
    const history = this.messages.slice(-8).map(m => ({ role: m.role, content: m.content }));
    this.http.post<any>(`${environment.apiBaseUrl}/chat/query`, { query: q, history }).subscribe({
      next: (res) => {
        this.loading = false;
        const msg: ChatMsg = {
          role: 'assistant',
          content: res?.answer || 'No answer returned.',
          citations: res?.citations || [],
          recommendations: res?.recommendations || [],
          sourcesUsed: res?.sources_used || [],
          insufficient: !!res?.insufficient_evidence,
          conflicts: res?.conflicts || []
        };
        this.messages.push(msg);
        this.lastSources = msg.sourcesUsed || [];
      },
      error: (e) => {
        this.loading = false;
        this.messages.push({ role: 'assistant', content: 'Error: ' + (e?.error?.error || e?.message || 'Request failed') });
      }
    });
  }
}
