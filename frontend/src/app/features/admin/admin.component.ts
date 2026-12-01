import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

@Component({
  standalone: true,
  imports: [CommonModule],
  styles: [` .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;margin-bottom:16px;} .grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;} .stat{background:#f8fafc;border:1px solid #e5e7eb;border-radius:12px;padding:16px;} .k{font-size:12px;color:var(--ekf-muted)} .v{font-size:24px;font-weight:700;} `],
  template: `
  <h2 style="margin:0 0 6px">Admin Dashboard</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">System administration, user/role management, and analytics (demo).</div>
  <div class="grid">
    <div class="stat"><div class="k">Roles</div><div class="v">ADMIN / EMPLOYEE</div></div>
    <div class="stat"><div class="k">Auth</div><div class="v">JWT + RBAC</div></div>
    <div class="stat"><div class="k">Data</div><div class="v">Synthetic</div></div>
  </div>
  <div class="card"><h3 style="margin-top:0">Admin capabilities</h3>
    <ul style="line-height:1.8;color:#334155">
      <li>User and role management (backend APIs scaffolded; full UI expansion in Phase 10).</li>
      <li>Document upload/reindex/delete controls.</li>
      <li>Audit logs and system analytics (planned in Phase 10).</li>
      <li>Permission-based retrieval enforcement in AI service.</li>
    </ul>
  </div>
  <div class="card"><h3 style="margin-top:0">Demo admin account</h3><div>admin@technova.demo / Admin@123 (synthetic demo only)</div></div>`
})
export class AdminComponent {}
