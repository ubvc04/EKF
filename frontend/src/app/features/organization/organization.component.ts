import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { HttpClient } from '@angular/common/http';
import { environment } from '../../../environments/environment';

@Component({ standalone: true, imports: [CommonModule], styles:[`
  .card{background:#fff;border:1px solid var(--ekf-border);border-radius:14px;padding:18px;margin-bottom:16px;}
  table{width:100%;border-collapse:collapse;font-size:13px} th,td{padding:8px;border-bottom:1px solid #eef2f7;text-align:left}
`], template: `
  <h2 style="margin:0 0 6px">Organizational Knowledge Explorer</h2>
  <div style="color:var(--ekf-muted); margin-bottom:16px">TechNova Solutions org structure (synthetic demo data).</div>
  <div class="card"><h3 style="margin-top:0">Departments</h3>
    <table><thead><tr><th>Name</th><th>Head</th><th>Location</th><th>Responsibilities</th></tr></thead>
    <tbody><tr *ngFor="let d of departments"><td>{{d.name}}</td><td>{{d.head}}</td><td>{{d.location}}</td><td>{{d.responsibilities}}</td></tr></tbody></table>
  </div>
  <div class="card"><h3 style="margin-top:0">Employees</h3>
    <table><thead><tr><th>Name</th><th>Email</th><th>Dept</th><th>Title</th><th>Manager</th></tr></thead>
    <tbody><tr *ngFor="let e of employees"><td>{{e.name}}</td><td>{{e.email}}</td><td>{{e.department}}</td><td>{{e.title}}</td><td>{{e.manager}}</td></tr></tbody></table>
  </div>
  <div class="card"><h3 style="margin-top:0">Projects</h3>
    <table><thead><tr><th>Name</th><th>Owner</th><th>Dept</th><th>Team</th><th>Status</th></tr></thead>
    <tbody><tr *ngFor="let p of projects"><td>{{p.name}}</td><td>{{p.owner}}</td><td>{{p.department}}</td><td>{{p.teamName}}</td><td>{{p.status}}</td></tr></tbody></table>
  </div>
` })
export class OrganizationComponent implements OnInit {
  departments: any[] = []; employees: any[] = []; projects: any[] = [];
  constructor(private http: HttpClient) {}
  ngOnInit() {
    this.http.get<any[]>(`${environment.apiBaseUrl}/org/departments`).subscribe({ next: r => this.departments = r });
    this.http.get<any[]>(`${environment.apiBaseUrl}/org/employees`).subscribe({ next: r => this.employees = r });
    this.http.get<any[]>(`${environment.apiBaseUrl}/org/projects`).subscribe({ next: r => this.projects = r });
  }
}
