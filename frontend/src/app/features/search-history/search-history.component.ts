import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';

@Component({
  standalone: true,
  imports: [CommonModule],
  styles: [` .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;} table{width:100%;border-collapse:collapse;} th,td{padding:10px;border-bottom:1px solid #eef2f7;text-align:left;font-size:13px;vertical-align:top;} `],
  template: `
  <h2 style="margin:0 0 6px">Search History</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">Your recent knowledge assistant queries and answers.</div>
  <div class="card">
    <table *ngIf="items.length; else empty">
      <thead><tr><th>Time</th><th>Query</th><th>Answer</th></tr></thead>
      <tbody><tr *ngFor="let i of items"><td>{{i.createdAt | date:'medium'}}</td><td>{{i.query}}</td><td>{{i.answer | slice:0:220}}{{i.answer?.length>220?'...':''}}</td></tr></tbody>
    </table>
    <ng-template #empty><div style="color:var(--ekf-muted)">No search history yet.</div></ng-template>
  </div>`
})
export class SearchHistoryComponent implements OnInit {
  items: any[] = [];
  constructor(private http: HttpClient) {}
  ngOnInit() { this.http.get<any[]>(`${environment.apiBaseUrl}/chat/history`).subscribe({ next: r => this.items = r, error: () => {} }); }
}
