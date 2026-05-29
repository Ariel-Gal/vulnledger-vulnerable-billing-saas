const API_BASE = import.meta.env.VITE_API_BASE || '';
const TOKEN_KEY = 'vulnledger_access_token';
const PROFILE_KEY = 'vulnledger_operator_profile';

export function saveSession(token, profile) {
  localStorage.setItem(TOKEN_KEY, token);
  localStorage.setItem(PROFILE_KEY, JSON.stringify(profile));
}

export function clearSession() {
  localStorage.removeItem(TOKEN_KEY);
  localStorage.removeItem(PROFILE_KEY);
}

export function getToken() {
  return localStorage.getItem(TOKEN_KEY);
}

export function getProfile() {
  try {
    return JSON.parse(localStorage.getItem(PROFILE_KEY) || '{}');
  } catch {
    return {};
  }
}

export async function apiFetch(path, options = {}) {
  const headers = new Headers(options.headers || {});
  const token = getToken();
  if (token) {
    headers.set('Authorization', `Bearer ${token}`);
  }
  if (options.body && !(options.body instanceof FormData)) {
    headers.set('Content-Type', 'application/json');
  }
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
    body: options.body && !(options.body instanceof FormData) ? JSON.stringify(options.body) : options.body,
  });
  const contentType = response.headers.get('content-type') || '';
  const payload = contentType.includes('application/json') ? await response.json() : await response.text();
  if (!response.ok) {
    const message = typeof payload === 'string' ? payload : payload.detail || 'Request failed';
    throw new Error(message);
  }
  return payload;
}

export async function login(email, password) {
  const params = new URLSearchParams({ email, password });
  return apiFetch(`/auth/login?${params.toString()}`, { method: 'POST' });
}

export async function listInvoices() {
  return apiFetch('/invoices');
}

export async function getInvoice(id) {
  return apiFetch(`/invoices/${id}`);
}

export async function getInvoiceHtml(id) {
  return apiFetch(`/invoices/${id}/html`);
}

export async function createInvoice(payload) {
  return apiFetch('/invoices', { method: 'POST', body: payload });
}

export async function updateInvoice(id, payload) {
  return apiFetch(`/invoices/${id}`, { method: 'PATCH', body: payload });
}

export async function previewLogo(url) {
  const params = new URLSearchParams({ url });
  return apiFetch(`/invoices/logo-preview?${params.toString()}`);
}

export async function runCustomerSearch(q) {
  const params = new URLSearchParams({ q });
  return apiFetch(`/reports/customer-search?${params.toString()}`);
}

export async function runSafeCustomerLookup(q) {
  const params = new URLSearchParams({ q });
  return apiFetch(`/reports/safe-customer-lookup?${params.toString()}`);
}

export async function exportReport(payload) {
  return apiFetch('/reports/export-shell', { method: 'POST', body: payload });
}

export async function exportReportSafe(payload) {
  return apiFetch('/reports/export-safe', { method: 'POST', body: payload });
}

export async function revenueBuilder(payload) {
  return apiFetch('/reports/revenue-builder', { method: 'POST', body: payload });
}

export async function csvReport() {
  return apiFetch('/reports/csv');
}

export async function checkout(payload) {
  return apiFetch('/payments/checkout', { method: 'POST', body: payload });
}

export async function safeCheckout(payload) {
  return apiFetch('/payments/checkout-safe', { method: 'POST', body: payload });
}

export async function markPaid(invoiceId) {
  const params = new URLSearchParams({ invoice_id: invoiceId });
  return apiFetch(`/payments/mark-paid?${params.toString()}`);
}

export async function requestRefund(payload) {
  return apiFetch('/payments/refund', { method: 'POST', body: payload });
}

export async function uploadAttachment(file) {
  const form = new FormData();
  form.append('file', file);
  return apiFetch('/uploads/attachment', { method: 'POST', body: form });
}

export async function uploadAvatarSafe(file) {
  const form = new FormData();
  form.append('file', file);
  return apiFetch('/uploads/avatar-safe', { method: 'POST', body: form });
}

export async function listTenants() {
  return apiFetch('/admin/tenants');
}

export async function listTenantsSafe() {
  return apiFetch('/admin/tenants-safe');
}

export async function loadDiscountRules(file) {
  const form = new FormData();
  form.append('file', file);
  return apiFetch('/admin/discount-rules/load', { method: 'POST', body: form });
}

export async function createImpersonationLink(payload) {
  return apiFetch('/support/impersonation-link', { method: 'POST', body: payload });
}

export function clientNavigate(target) {
  window.location.href = target;
}
