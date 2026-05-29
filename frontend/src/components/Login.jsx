import { useMemo, useState } from 'react';
import { clientNavigate, login, saveSession } from '../api/client.js';
import { demoAccounts } from '../data/mockData.js';

export default function Login({ onAuthenticated }) {
  const [email, setEmail] = useState('alice@acme.example');
  const [password, setPassword] = useState('password123');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const selectedAccount = useMemo(() => demoAccounts.find((account) => account.email === email), [email]);

  async function submit(event) {
    event.preventDefault();
    setError('');
    setLoading(true);
    try {
      const result = await login(email, password);
      const profile = selectedAccount || { email, role: 'operator', tenant: 'Demo Workspace' };
      saveSession(result.access_token, profile);
      const nextTarget = new URLSearchParams(window.location.search).get('next');
      if (nextTarget) {
        clientNavigate(nextTarget);
        return;
      }
      onAuthenticated(profile);
    } catch (err) {
      setError(err.message || 'Login failed');
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="login-page">
      <section className="login-hero">
        <div className="brand-logo large">VL</div>
        <p className="eyebrow">VulnLedger Cloud Billing</p>
        <h1>Finance operations that look production-ready, but are intentionally insecure.</h1>
        <p>
          This React client is part of the scanner benchmark. It includes realistic dashboards, forms,
          admin workflows, frontend API calls, and several safe and unsafe implementation patterns.
        </p>
        <div className="hero-grid">
          <div><strong>38</strong><span>active tenants</span></div>
          <div><strong>$428k</strong><span>monthly revenue</span></div>
          <div><strong>17</strong><span>payment exceptions</span></div>
        </div>
      </section>
      <section className="login-card">
        <h2>Sign in to console</h2>
        <p className="muted">Use one of the seeded benchmark users.</p>
        <form onSubmit={submit}>
          <label>
            Email
            <select value={email} onChange={(event) => setEmail(event.target.value)}>
              {demoAccounts.map((account) => (
                <option key={account.email} value={account.email}>{account.email} · {account.role}</option>
              ))}
            </select>
          </label>
          <label>
            Password
            <input value={password} onChange={(event) => setPassword(event.target.value)} type="password" />
          </label>
          {error && <div className="form-error">{error}</div>}
          <button className="primary-button" disabled={loading}>{loading ? 'Signing in...' : 'Sign in'}</button>
        </form>
        <div className="credential-list">
          {demoAccounts.map((account) => (
            <button key={account.email} onClick={() => { setEmail(account.email); setPassword(account.password); }}>
              <strong>{account.email}</strong>
              <span>{account.role} · {account.tenant}</span>
            </button>
          ))}
        </div>
      </section>
    </main>
  );
}
