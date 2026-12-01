import { Injectable, signal, computed } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { environment } from '../../environments/environment';
import { tap } from 'rxjs';

export interface AuthUser { userId: string; email: string; fullName: string; role: string; department?: string; }
export interface AuthResponse extends AuthUser { token: string; }

@Injectable({ providedIn: 'root' })
export class AuthService {
  private readonly key = 'ekf_auth';
  private readonly _user = signal<AuthResponse | null>(this.load());
  readonly user = this._user.asReadonly();
  readonly isLoggedIn = computed(() => !!this._user()?.token);
  readonly isAdmin = computed(() => this._user()?.role === 'ADMIN');

  constructor(private http: HttpClient, private router: Router) {}

  private load(): AuthResponse | null {
    try { return JSON.parse(localStorage.getItem(this.key) || 'null'); } catch { return null; }
  }
  private save(val: AuthResponse | null) {
    if (val) localStorage.setItem(this.key, JSON.stringify(val)); else localStorage.removeItem(this.key);
    this._user.set(val);
  }
  get token(): string | null { return this._user()?.token ?? null; }

  login(email: string, password: string) {
    return this.http.post<AuthResponse>(`${environment.apiBaseUrl}/auth/login`, { email, password }).pipe(tap(r => this.save(r)));
  }
  register(email: string, password: string, fullName: string, department?: string) {
    return this.http.post<AuthResponse>(`${environment.apiBaseUrl}/auth/register`, { email, password, fullName, department }).pipe(tap(r => this.save(r)));
  }
  logout() { this.save(null); this.router.navigate(['/login']); }
}
