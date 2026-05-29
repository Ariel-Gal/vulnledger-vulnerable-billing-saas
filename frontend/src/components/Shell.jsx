import { sidebarItems } from '../data/mockData.js';
import { clearSession, getProfile } from '../api/client.js';

export default function Shell({ active, onNavigate, children, onLogout }) {
  const profile = getProfile();
  function logout() {
    clearSession();
    onLogout();
  }
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand-card">
          <div className="brand-logo">VL</div>
          <div>
            <strong>VulnLedger</strong>
            <span>Billing Operations Console</span>
          </div>
        </div>
        <nav className="nav-list">
          {sidebarItems.map((item) => (
            <button
              key={item.id}
              className={active === item.id ? 'nav-item active' : 'nav-item'}
              onClick={() => onNavigate(item.id)}
            >
              <span>{item.label}</span>
              {item.badge && <em>{item.badge}</em>}
            </button>
          ))}
        </nav>
        <div className="sandbox-card">
          <strong>Benchmark mode</strong>
          <p>This console intentionally calls unsafe and safe endpoints so scanners can compare behavior.</p>
        </div>
      </aside>
      <main className="workspace">
        <header className="topbar">
          <div>
            <p className="eyebrow">Acme Holdings workspace</p>
            <h1>{titleFor(active)}</h1>
          </div>
          <div className="user-pill">
            <div className="avatar">{(profile.email || 'u').slice(0, 1).toUpperCase()}</div>
            <div>
              <strong>{profile.email || 'demo operator'}</strong>
              <span>{profile.role || 'finance_admin'}</span>
            </div>
            <button className="ghost-button" onClick={logout}>Log out</button>
          </div>
        </header>
        {children}
      </main>
    </div>
  );
}

function titleFor(active) {
  const titles = {
    dashboard: 'Revenue dashboard',
    invoices: 'Invoice operations',
    payments: 'Payment workflows',
    reports: 'Finance reports',
    uploads: 'Customer files',
    admin: 'Administrative tools',
    settings: 'Workspace settings',
  };
  return titles[active] || 'VulnLedger';
}
