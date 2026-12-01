import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';
import { AuthService } from '../../core/auth.service';

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule],
  styles: [`
    .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;margin-bottom:16px;}
    table{width:100%;border-collapse:collapse;} th,td{padding:10px;border-bottom:1px solid #eef2f7;text-align:left;font-size:13px;}
    .btn{padding:8px 12px;border:none;border-radius:8px;background:#0b5fff;color:#fff;cursor:pointer;} .btn.danger{background:#dc2626;}
    input,select{padding:8px;border:1px solid #d7dde5;border-radius:8px;margin-right:8px;margin-bottom:8px;}
    .status{padding:2px 8px;border-radius:999px;font-size:12px;background:#e2e8f0;} .status.INDEXED{background:#dcfce7;color:#166534;} .status.FAILED{background:#fee2e2;color:#991b1b;}
  `],
  template: `
  <h2 style="margin:0 0 6px">Document Management</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">Upload, index, reindex, and manage enterprise documents. Synthetic demo data only.</div>
  <div class="card" *ngIf="auth.isAdmin()">
    <h3 style="margin-top:0">Upload document</h3>
    <input type="file" (change)="onFile($event)">
    <input [(ngModel)]="department" placeholder="Department" />
    <select [(ngModel)]="sourceType"><option value="document">document</option><option value="policy">policy</option><option value="it_guide">it_guide</option><option value="security">security</option><option value="project">project</option><option value="handbook">handbook</option></select>
    <button class="btn" (click)="upload()" [disabled]="!file || uploading">{{uploading?'Uploading...':'Upload & Index'}}</button>
    <div style="color:#b91c1c; margin-top:8px" *ngIf="error">{{error}}</div>
  </div>
  <div class="card">
    <h3 style="margin-top:0">Documents</h3>
    <table>
      <thead><tr><th>Name</th><th>Dept</th><th>Type</th><th>Status</th><th>Chunks</th><th>Actions</th></tr></thead>
      <tbody>
        <tr *ngFor="let d of docs">
          <td>{{d.name}}</td><td>{{d.department}}</td><td>{{d.sourceType}}</td>
          <td><span class="status" [ngClass]="d.status">{{d.status}}</span></td><td>{{d.chunkCount}}</td>
          <td *ngIf="auth.isAdmin()">
            <button class="btn" (click)="reindex(d.id)" style="margin-right:6px">Reindex</button>
            <button class="btn danger" (click)="remove(d.id)">Delete</button>
          </td>
          <td *ngIf="!auth.isAdmin()">View only</td>
        </tr>
      </tbody>
    </table>
  </div>`
})
export class DocumentsComponent implements OnInit {
  docs: any[] = []; file: File | null = null; department = 'General'; sourceType = 'document'; uploading = false; error = '';
  constructor(private http: HttpClient, public auth: AuthService) {}
  ngOnInit() { this.load(); }
  load() { this.http.get<any[]>(`${environment.apiBaseUrl}/documents`).subscribe({ next: d => this.docs = d, error: e => this.error = e?.message || 'Failed to load' }); }
  onFile(e: any) { this.file = e.target.files?.[0] || null; }
  upload() {
    if (!this.file) return; this.uploading = true; this.error = '';
    const fd = new FormData(); fd.append('file', this.file); fd.append('department', this.department); fd.append('sourceType', this.sourceType);
    this.http.post(`${environment.apiBaseUrl}/documents/upload`, fd).subscribe({ next: () => { this.uploading = false; this.file = null; this.load(); }, error: e => { this.uploading = false; this.error = e?.error?.error || e?.message; } });
  }
  reindex(id: string) { this.http.post(`${environment.apiBaseUrl}/documents/${id}/reindex`, {}).subscribe({ next: () => this.load(), error: e => this.error = e?.error?.error || e?.message }); }
  remove(id: string) { if (!confirm('Delete document and indexed chunks?')) return; this.http.delete(`${environment.apiBaseUrl}/documents/${id}`).subscribe({ next: () => this.load(), error: e => this.error = e?.error?.error || e?.message }); }
}
