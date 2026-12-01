import { Component } from '@angular/core';
import { RouterOutlet } from '@angular/router';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet],
  template: `
    <div class="demo-banner">DEMONSTRATION DATA — TechNova Solutions synthetic enterprise dataset. Not actual LTM data or policies.</div>
    <router-outlet />
  `
})
export class AppComponent {}
