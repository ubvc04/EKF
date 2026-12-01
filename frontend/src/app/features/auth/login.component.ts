import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../core/auth.service';

@Component({
  standalone: true,
  imports: [CommonModule, FormsModule],
  styles: [`
    .wrap { min-height: calc(100vh - 38px); display:flex; align-items:center; justify-content:center; padding:24px; }
    .card { width:100%; max-width:440px; background:#fff; border:1px solid var(--ekf-border); border-radius:16px; padding:28px; box-shadow:0 8px 30px rgba(15,23,42,.06); }
    h1 { margin:0 0 4px; font-size:24px; } .muted{color:var(--ekf-muted); font-size:14px; margin-bottom:20px;}
    label{display:block; font-size:13px; margin:10px 0 6px;} input{width:100%; padding:11px 12px; border:1px solid #d7dde5; border-radius:10px;}
    button{width:100%; margin-top:16px; padding:11px 12px; border:none; border-radius:10px; background:var(--ekf-primary); color:#fff; font-weight:600; cursor:pointer;}
    .err{color:#b91c1c; font-size:13px; margin-top:10px;} .hint{font-size:12px; color:var(--ekf-muted); margin-top:16px; line-height:1.5;}
  `],
  template: `
  <div class="wrap">
    <div class="card">
      <h1>Enterprise Knowledge Fabric</h1>
      <div class="muted">Sign in to TechNova Solutions demo workspace</div>
      <label>Email</label>
      <input [(ngModel)]="email" type="email" placeholder="admin@technova.demo">
      <label>Password</label>
      <input [(ngModel)]="password" type="password" placeholder="Password">
      <button (click)="login()" [disabled]="loading">{{loading ? 'Signing in...' : 'Sign in'}}</button>
      <div class="err" *ngIf="error">{{error}}</div>
      <div class="hint">
        Demo accounts (synthetic):<br>
        Admin: admin@technova.demo / Admin@123<br>
        Employee: employee@technova.demo / Employee@123
      </div>
    </div>
  </div>`
})
export class LoginComponent {
  email = 'admin@technova.demo';
  password = 'Admin@123';
  loading = false;
  error = '';
  constructor(private auth: AuthService, private router: Router) {}
  login() {
    this.loading = true; this.error = '';
    this.auth.login(this.email, this.password).subscribe({
      next: () => { this.loading = false; this.router.navigate(['/dashboard']); },
      error: (e) => { this.loading = false; this.error = e?.error?.error || e?.message || 'Login failed'; }
    });
  }
}
