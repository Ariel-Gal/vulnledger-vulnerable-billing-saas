import { useState } from 'react';
import { csvReport, exportReport, exportReportSafe, revenueBuilder, runCustomerSearch, runSafeCustomerLookup } from '../api/client.js';
import OutputPanel from './OutputPanel.jsx';

export default function Reports() {
  const [query, setQuery] = useState('acme');
  const [reportName, setReportName] = useState('monthly_revenue');
  const [builder, setBuilder] = useState({ report_name: 'tenant_revenue', tenant_id: 1, include_archived: false, include_test_accounts: false });
  const [result, setResult] = useState(null);

  async function searchCustomers(useSafeEndpoint) {
    setResult(useSafeEndpoint ? await runSafeCustomerLookup(query) : await runCustomerSearch(query));
  }

  async function runExport(useSafeEndpoint) {
    const payload = { report_name: reportName, tenant_id: Number(builder.tenant_id), include_archived: builder.include_archived, include_test_accounts: builder.include_test_accounts };
    setResult(useSafeEndpoint ? await exportReportSafe(payload) : await exportReport(payload));
  }

  async function buildRevenue() {
    setResult(await revenueBuilder({ ...builder, tenant_id: Number(builder.tenant_id) }));
  }

  async function loadCsv() {
    setResult(await csvReport());
  }

  return (
    <div className="page-stack">
      <section className="content-grid three-columns">
        <article className="panel">
          <div className="section-header"><h2>Customer search</h2></div>
          <p className="muted">Compare raw report search and parameterized lookup behavior.</p>
          <div className="stacked-form">
            <label>Customer query<input value={query} onChange={(e) => setQuery(e.target.value)} /></label>
            <button className="primary-button" onClick={() => searchCustomers(false)}>Run search</button>
            <button className="secondary-button" onClick={() => searchCustomers(true)}>Run safe lookup</button>
          </div>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Report export</h2></div>
          <p className="muted">The export runner mimics custom finance report generation.</p>
          <div className="stacked-form">
            <label>Report name<input value={reportName} onChange={(e) => setReportName(e.target.value)} /></label>
            <button className="primary-button" onClick={() => runExport(false)}>Export report</button>
            <button className="secondary-button" onClick={() => runExport(true)}>Export safe report</button>
          </div>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Revenue builder</h2></div>
          <div className="stacked-form">
            <label>Tenant ID<input type="number" value={builder.tenant_id} onChange={(e) => setBuilder({ ...builder, tenant_id: e.target.value })} /></label>
            <label className="checkbox-row"><input type="checkbox" checked={builder.include_archived} onChange={(e) => setBuilder({ ...builder, include_archived: e.target.checked })} /> Include archived</label>
            <label className="checkbox-row"><input type="checkbox" checked={builder.include_test_accounts} onChange={(e) => setBuilder({ ...builder, include_test_accounts: e.target.checked })} /> Include test accounts</label>
            <button className="primary-button" onClick={buildRevenue}>Build revenue report</button>
            <button className="ghost-button" onClick={loadCsv}>Download CSV preview</button>
          </div>
        </article>
      </section>

      <OutputPanel title="Report response" value={result} />
    </div>
  );
}
