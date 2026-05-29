import { useState } from 'react';
import { clearSession, getProfile } from '../api/client.js';

export default function Settings({ onLogout }) {
  const [profile] = useState(getProfile());
  const [webhookUrl, setWebhookUrl] = useState('https://partners.example.test/vulnledger/events');
  const [allowCsvFormula, setAllowCsvFormula] = useState(false);
  const [trustedDomains, setTrustedDomains] = useState('acme.test, northwind.test, globex.test');

  function resetDemo() {
    clearSession();
    onLogout();
  }

  return (
    <div className="page-stack">
      <section className="content-grid two-columns">
        <article className="panel">
          <div className="section-header"><h2>Workspace profile</h2></div>
          <div className="settings-list">
            <div><span>Signed in as</span><strong>{profile.email || 'demo operator'}</strong></div>
            <div><span>Role</span><strong>{profile.role || 'finance_admin'}</strong></div>
            <div><span>Tenant</span><strong>{profile.tenant || 'Acme Holdings'}</strong></div>
            <div><span>Environment</span><strong>{import.meta.env.VITE_BRAND_ENV || 'demo'}</strong></div>
          </div>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Integration settings</h2></div>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Webhook URL<input value={webhookUrl} onChange={(event) => setWebhookUrl(event.target.value)} /></label>
            <label>Trusted invoice domains<textarea value={trustedDomains} onChange={(event) => setTrustedDomains(event.target.value)} /></label>
            <label className="checkbox-row"><input type="checkbox" checked={allowCsvFormula} onChange={(event) => setAllowCsvFormula(event.target.checked)} /> Allow formulas in exported CSV files</label>
            <button className="secondary-button">Save local preferences</button>
          </form>
        </article>
      </section>

      <section className="panel danger-panel">
        <div>
          <p className="eyebrow">Benchmark controls</p>
          <h2>Reset local client state</h2>
          <p>This removes local demo session data from the browser and returns to the sign-in screen.</p>
        </div>
        <button className="danger-button" onClick={resetDemo}>Reset browser state</button>
      </section>
    </div>
  );
}
