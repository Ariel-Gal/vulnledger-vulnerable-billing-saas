export function showToast(message) {
  const el = document.getElementById('toast');
  el.textContent = message;
  el.hidden = false;
}

export function renderInvoicePreview(invoice) {
  const el = document.getElementById('invoice-preview');
  el.innerHTML = `<h2>${invoice.customer_email}</h2><section>${invoice.notes}</section>`;
}

export function renderInvoicePreviewSafe(invoice) {
  const el = document.getElementById('invoice-preview');
  const h2 = document.createElement('h2');
  h2.textContent = invoice.customer_email;
  const section = document.createElement('section');
  section.textContent = invoice.notes;
  el.replaceChildren(h2, section);
}
