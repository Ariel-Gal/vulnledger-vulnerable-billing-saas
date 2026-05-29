import { useEffect, useMemo, useState } from 'react';
import { createInvoice, getInvoice, getInvoiceHtml, listInvoices, previewLogo, updateInvoice } from '../api/client.js';
import { mockInvoices } from '../data/mockData.js';
import OutputPanel from './OutputPanel.jsx';
import StatusBadge from './StatusBadge.jsx';

export default function Invoices() {
  const [invoices, setInvoices] = useState(mockInvoices);
  const [selectedId, setSelectedId] = useState('1');
  const [selectedInvoice, setSelectedInvoice] = useState(null);
  const [rawHtml, setRawHtml] = useState('');
  const [logoUrl, setLogoUrl] = useState('http://example.com/logo.svg');
  const [logoResult, setLogoResult] = useState(null);
  const [newInvoice, setNewInvoice] = useState({ customer_email: 'new.customer@example.test', amount_cents: 12500, currency: 'USD', notes: 'Quarterly platform subscription' });
  const [statusMessage, setStatusMessage] = useState('');

  useEffect(() => {
    listInvoices().then(setInvoices).catch(() => setInvoices(mockInvoices));
  }, []);

  const totalOpen = useMemo(() => invoices.reduce((sum, invoice) => sum + Number(invoice.amount_cents || 0), 0), [invoices]);

  async function loadInvoice() {
    setStatusMessage('');
    const invoice = await getInvoice(selectedId);
    setSelectedInvoice(invoice);
  }

  async function loadRawHtml() {
    setStatusMessage('');
    const html = await getInvoiceHtml(selectedId);
    setRawHtml(html);
  }

  async function submitInvoice(event) {
    event.preventDefault();
    const result = await createInvoice({ ...newInvoice, amount_cents: Number(newInvoice.amount_cents) });
    setStatusMessage(`Created invoice reference ${result.reference}`);
    const refreshed = await listInvoices().catch(() => invoices);
    setInvoices(refreshed);
  }

  async function saveNotes() {
    const result = await updateInvoice(selectedId, { notes: selectedInvoice?.notes || '', status: selectedInvoice?.status || 'open' });
    setStatusMessage(JSON.stringify(result));
  }

  async function previewRemoteLogo() {
    const result = await previewLogo(logoUrl);
    setLogoResult(result);
  }

  return (
    <div className="page-stack">
      <section className="content-grid two-columns">
        <article className="panel large-panel">
          <div className="section-header">
            <div>
              <p className="eyebrow">Invoice ledger</p>
              <h2>Invoices by current tenant</h2>
            </div>
            <div className="metric-chip">Total listed: ${(totalOpen / 100).toLocaleString()}</div>
          </div>
          <table className="data-table">
            <thead>
              <tr><th>ID</th><th>Customer</th><th>Amount</th><th>Status</th><th></th></tr>
            </thead>
            <tbody>
              {invoices.map((invoice) => (
                <tr key={invoice.id}>
                  <td>#{invoice.id}</td>
                  <td>{invoice.customer_email}</td>
                  <td>{formatMoney(invoice.amount_cents, invoice.currency)}</td>
                  <td><StatusBadge value={invoice.status} /></td>
                  <td><button className="ghost-button" onClick={() => { setSelectedId(String(invoice.id)); setSelectedInvoice(invoice); }}>Open</button></td>
                </tr>
              ))}
            </tbody>
          </table>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Create invoice</h2></div>
          <form className="stacked-form" onSubmit={submitInvoice}>
            <label>Customer email<input value={newInvoice.customer_email} onChange={(e) => setNewInvoice({ ...newInvoice, customer_email: e.target.value })} /></label>
            <label>Amount cents<input type="number" value={newInvoice.amount_cents} onChange={(e) => setNewInvoice({ ...newInvoice, amount_cents: e.target.value })} /></label>
            <label>Currency<input value={newInvoice.currency} onChange={(e) => setNewInvoice({ ...newInvoice, currency: e.target.value })} /></label>
            <label>Notes<textarea value={newInvoice.notes} onChange={(e) => setNewInvoice({ ...newInvoice, notes: e.target.value })} /></label>
            <button className="primary-button">Create invoice</button>
          </form>
        </article>
      </section>

      <section className="content-grid two-columns">
        <article className="panel">
          <div className="section-header"><h2>Invoice inspector</h2></div>
          <div className="inline-form">
            <input value={selectedId} onChange={(e) => setSelectedId(e.target.value)} placeholder="Invoice ID" />
            <button className="secondary-button" onClick={loadInvoice}>Load JSON</button>
            <button className="secondary-button" onClick={loadRawHtml}>Load HTML</button>
          </div>
          {selectedInvoice && (
            <div className="detail-card">
              <strong>Invoice #{selectedInvoice.id}</strong>
              <span>{selectedInvoice.customer_email}</span>
              <textarea value={selectedInvoice.notes || ''} onChange={(e) => setSelectedInvoice({ ...selectedInvoice, notes: e.target.value })} />
              <button className="primary-button" onClick={saveNotes}>Save notes</button>
              <div className="rendered-note" dangerouslySetInnerHTML={{ __html: selectedInvoice.notes || '<em>No notes</em>' }} />
            </div>
          )}
        </article>

        <article className="panel">
          <div className="section-header"><h2>Customer logo preview</h2></div>
          <p className="muted">The previewer fetches a remote URL through the backend, matching a common billing portal feature.</p>
          <div className="inline-form">
            <input value={logoUrl} onChange={(e) => setLogoUrl(e.target.value)} />
            <button className="secondary-button" onClick={previewRemoteLogo}>Preview</button>
          </div>
          <OutputPanel value={logoResult} compact />
        </article>
      </section>

      <OutputPanel title="Raw invoice HTML" value={rawHtml} />
      {statusMessage && <div className="toast">{statusMessage}</div>}
    </div>
  );
}

function formatMoney(cents, currency = 'USD') {
  return new Intl.NumberFormat('en-US', { style: 'currency', currency }).format(Number(cents || 0) / 100);
}
