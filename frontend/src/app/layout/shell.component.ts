import { Component, computed } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { CommonModule } from '@angular/common';
import { AuthService } from '../core/auth.service';

@Component({
  selector: 'app-shell',
  standalone: true,
  imports: [CommonModule, RouterOutlet, RouterLink, RouterLinkActive],
  styles: [`
    .shell { display:flex; min-height: calc(100vh - 38px); }
    .sidebar { width: 250px; background:#0f172a; color:#e2e8f0; padding:20px 14px; display:flex; flex-direction:column; }
    .brand { font-weight:700; font-size:18px; margin-bottom:4px; color:#fff; }
    .sub { font-size:12px; color:#94a3b8; margin-bottom:24px; }
    .nav a { display:block; padding:10px 12px; border-radius:8px; color:#cbd5e1; text-decoration:none; margin-bottom:4px; font-size:14px; }
    .nav a.active, .nav a:hover { background:#1e293b; color:#fff; }
    .spacer { flex:1; }
    .user { font-size:12px; color:#94a3b8; margin-bottom:10px; }
    .logout { background:#1e293b; color:#fff; border:none; padding:10px 12px; border-radius:8px; cursor:pointer; width:100%; }
    .main { flex:1; padding:24px; overflow:auto; }
    @media (max-width: 900px){ .shell{flex-direction:column;} .sidebar{width:100%;} }
  `],
  template: `
  <div class="shell">
    <aside class="sidebar">
      <div class="brand">Enterprise Knowledge Fabric</div>
      <div class="sub">TechNova Solutions • Demo</div>
      <nav class="nav">
        <a routerLink="/dashboard" routerLinkActive="active">Dashboard</a>
        <a routerLink="/assistant" routerLinkActive="active">AI Assistant</a>
        <a routerLink="/documents" routerLinkActive="active">Documents</a>
        <a routerLink="/conversations" routerLinkActive="active">Conversations</a>
        <a routerLink="/organization" routerLinkActive="active">Organization</a>
        <a routerLink="/it-support" routerLinkActive="active">IT Support</a>
        <a routerLink="/knowledge-graph" routerLinkActive="active">Knowledge Graph</a>
        <a routerLink="/search-history" routerLinkActive="active">Search History</a>
        <a *ngIf="auth.isAdmin()" routerLink="/admin" routerLinkActive="active">Admin</a>
      </nav>
      <div class="spacer"></div>
      <div class="user" *ngIf="auth.user() as u">{{u.fullName}} ({{u.role}})<br>{{u.email}}</div>
      <button class="logout" (click)="auth.logout()">Logout</button>
    </aside>
    <main class="main"><router-outlet /></main>
  </div>
  `
})
export class ShellComponent {
  constructor(public auth: AuthService) {}
}
