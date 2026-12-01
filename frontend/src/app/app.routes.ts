import { Routes } from '@angular/router';
import { authGuard } from './core/auth.guard';
import { adminGuard } from './core/admin.guard';

export const routes: Routes = [
  { path: 'login', loadComponent: () => import('./features/auth/login.component').then(m => m.LoginComponent) },
  {
    path: '',
    loadComponent: () => import('./layout/shell.component').then(m => m.ShellComponent),
    canActivate: [authGuard],
    children: [
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
      { path: 'dashboard', loadComponent: () => import('./features/dashboard/dashboard.component').then(m => m.DashboardComponent) },
      { path: 'assistant', loadComponent: () => import('./features/assistant/assistant.component').then(m => m.AssistantComponent) },
      { path: 'documents', loadComponent: () => import('./features/documents/documents.component').then(m => m.DocumentsComponent) },
      { path: 'conversations', loadComponent: () => import('./features/conversations/conversations.component').then(m => m.ConversationsComponent) },
      { path: 'organization', loadComponent: () => import('./features/organization/organization.component').then(m => m.OrganizationComponent) },
      { path: 'it-support', loadComponent: () => import('./features/it-support/it-support.component').then(m => m.ItSupportComponent) },
      { path: 'knowledge-graph', loadComponent: () => import('./features/knowledge-graph/knowledge-graph.component').then(m => m.KnowledgeGraphComponent) },
      { path: 'search-history', loadComponent: () => import('./features/search-history/search-history.component').then(m => m.SearchHistoryComponent) },
      { path: 'admin', canActivate: [adminGuard], loadComponent: () => import('./features/admin/admin.component').then(m => m.AdminComponent) },
    ]
  },
  { path: '**', redirectTo: '' }
];
