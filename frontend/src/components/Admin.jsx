import { useState } from 'react';
import { createImpersonationLink, listTenants, listTenantsSafe, loadDiscountRules } from '../api/client.js';
import OutputPanel from './OutputPanel.jsx';

export default function Admin() {
  const [rulesFile, setRulesFile] = useState(null);
  const [impersonation, setImpersonation] = useState({ tenant_id: 1, user_email: 'bob@acme.example', requested_role: 'admin', duration_minutes: 60 });
  const [result, setResult] = useState(null);

  async function tenants(useSafeEndpoint) {
    setResult(useSafeEndpoint ? await listTenantsSafe() : await listTenants());
  }

  async function importRules() {
    if (!rulesFile) {
      setResult({ error: 'Choose a YAML file first' });
      return;
    }
    setResult(await loadDiscountRules(rulesFile));
  }

  async function createLink() {
    setResult(await createImpersonationLink({ ...impersonation, tenant_id: Number(impersonation.tenant_id), duration_minutes: Number(impersonation.duration_minutes) }));
  }

  return (
    <div className="page-stack">
      <section className="content-grid three-columns">
        <article className="panel">
          <div className="section-header"><h2>Tenant directory</h2></div>
          <p className="muted">Administrative view for tenant metadata and account operations.</p>
          <div className="button-column">
            <button className="primary-button" onClick={() => tenants(false)}>List tenants</button>
            <button className="secondary-button" onClick={() => tenants(true)}>List tenants safe</button>
          </div>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Discount rules</h2></div>
          <p className="muted">Import partner pricing policies as YAML.</p>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Rules file<input type="file" accept=".yml,.yaml,.txt" onChange={(e) => setRulesFile(e.target.files?.[0] || null)} /></label>
            <button className="primary-button" onClick={importRules}>Load rules</button>
          </form>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Support access</h2></div>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Tenant ID<input type="number" value={impersonation.tenant_id} onChange={(e) => setImpersonation({ ...impersonation, tenant_id: e.target.value })} /></label>
            <label>User email<input value={impersonation.user_email} onChange={(e) => setImpersonation({ ...impersonation, user_email: e.target.value })} /></label>
            <label>Requested role<input value={impersonation.requested_role} onChange={(e) => setImpersonation({ ...impersonation, requested_role: e.target.value })} /></label>
            <label>Duration minutes<input type="number" value={impersonation.duration_minutes} onChange={(e) => setImpersonation({ ...impersonation, duration_minutes: e.target.value })} /></label>
            <button className="primary-button" onClick={createLink}>Create impersonation link</button>
          </form>
        </article>
      </section>
      <OutputPanel title="Admin response" value={result} />
    </div>
  );
}
