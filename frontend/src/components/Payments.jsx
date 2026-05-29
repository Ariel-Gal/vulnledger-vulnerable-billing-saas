import { useState } from 'react';
import { checkout, markPaid, requestRefund, safeCheckout } from '../api/client.js';
import { mockPayments } from '../data/mockData.js';
import OutputPanel from './OutputPanel.jsx';
import StatusBadge from './StatusBadge.jsx';

export default function Payments() {
  const [checkoutForm, setCheckoutForm] = useState({ invoice_id: 1, amount_cents: 100, currency: 'USD', success_url: '/dashboard' });
  const [refundForm, setRefundForm] = useState({ payment_id: 1, amount_cents: 100, reason: 'customer requested adjustment' });
  const [result, setResult] = useState(null);

  async function runCheckout(useSafeEndpoint) {
    const payload = { ...checkoutForm, invoice_id: Number(checkoutForm.invoice_id), amount_cents: Number(checkoutForm.amount_cents) };
    setResult(useSafeEndpoint ? await safeCheckout(payload) : await checkout(payload));
  }

  async function payByGet() {
    setResult(await markPaid(checkoutForm.invoice_id));
  }

  async function refund() {
    const payload = { ...refundForm, payment_id: Number(refundForm.payment_id), amount_cents: Number(refundForm.amount_cents) };
    setResult(await requestRefund(payload));
  }

  return (
    <div className="page-stack">
      <section className="content-grid two-columns">
        <article className="panel large-panel">
          <div className="section-header">
            <div>
              <p className="eyebrow">Payment operations</p>
              <h2>Recent payment attempts</h2>
            </div>
            <button className="ghost-button">Export</button>
          </div>
          <table className="data-table">
            <thead><tr><th>Payment</th><th>Customer</th><th>Amount</th><th>Method</th><th>Status</th></tr></thead>
            <tbody>
              {mockPayments.map((payment) => (
                <tr key={payment.id}>
                  <td>{payment.id}</td>
                  <td>{payment.customer}</td>
                  <td>{payment.amount}</td>
                  <td>{payment.method}</td>
                  <td><StatusBadge value={payment.status} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </article>

        <article className="panel">
          <div className="section-header"><h2>Checkout session</h2></div>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Invoice ID<input type="number" value={checkoutForm.invoice_id} onChange={(e) => setCheckoutForm({ ...checkoutForm, invoice_id: e.target.value })} /></label>
            <label>Client amount cents<input type="number" value={checkoutForm.amount_cents} onChange={(e) => setCheckoutForm({ ...checkoutForm, amount_cents: e.target.value })} /></label>
            <label>Currency<input value={checkoutForm.currency} onChange={(e) => setCheckoutForm({ ...checkoutForm, currency: e.target.value })} /></label>
            <label>Success URL<input value={checkoutForm.success_url} onChange={(e) => setCheckoutForm({ ...checkoutForm, success_url: e.target.value })} /></label>
            <div className="button-row">
              <button className="primary-button" onClick={() => runCheckout(false)}>Create session</button>
              <button className="secondary-button" onClick={() => runCheckout(true)}>Safe session</button>
              <button className="ghost-button" onClick={payByGet}>Mark paid</button>
            </div>
          </form>
        </article>
      </section>

      <section className="content-grid two-columns">
        <article className="panel">
          <div className="section-header"><h2>Refund request</h2></div>
          <form className="stacked-form" onSubmit={(event) => event.preventDefault()}>
            <label>Payment ID<input type="number" value={refundForm.payment_id} onChange={(e) => setRefundForm({ ...refundForm, payment_id: e.target.value })} /></label>
            <label>Amount cents<input type="number" value={refundForm.amount_cents} onChange={(e) => setRefundForm({ ...refundForm, amount_cents: e.target.value })} /></label>
            <label>Reason<textarea value={refundForm.reason} onChange={(e) => setRefundForm({ ...refundForm, reason: e.target.value })} /></label>
            <button className="primary-button" onClick={refund}>Submit refund</button>
          </form>
        </article>
        <OutputPanel title="Payment API response" value={result} />
      </section>
    </div>
  );
}
