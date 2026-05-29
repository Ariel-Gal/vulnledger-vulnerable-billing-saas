import React, { useState } from 'react';

export default function App() {
  const [invoice, setInvoice] = useState(null);
  const [query, setQuery] = useState('');

  async function loadInvoice() {
    const res = await fetch(`/invoices/${query}`);
    setInvoice(await res.json());
  }

  return (
    <main>
      <h1>VulnLedger</h1>
      <input value={query} onChange={e => setQuery(e.target.value)} />
      <button onClick={loadInvoice}>Load invoice</button>
      {invoice && <section dangerouslySetInnerHTML={{ __html: invoice.notes }} />}
    </main>
  );
}
