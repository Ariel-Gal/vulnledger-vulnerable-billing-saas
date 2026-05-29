export const demoAccounts = [
  { email: 'alice@acme.example', password: 'password123', role: 'admin', tenant: 'Acme Corp' },
  { email: 'bob@acme.example', password: 'password123', role: 'billing', tenant: 'Acme Corp' },
  { email: 'eve@globex.example', password: 'password123', role: 'billing', tenant: 'Globex Ltd' },
  { email: 'sam@support.example', password: 'password123', role: 'support', tenant: 'Initech' },
];

export const sidebarItems = [
  { id: 'dashboard', label: 'Dashboard', badge: null },
  { id: 'invoices', label: 'Invoices', badge: '12' },
  { id: 'payments', label: 'Payments', badge: null },
  { id: 'reports', label: 'Reports', badge: 'new' },
  { id: 'uploads', label: 'Files', badge: null },
  { id: 'admin', label: 'Admin', badge: null },
  { id: 'settings', label: 'Settings', badge: null },
];

export const kpis = [
  { label: 'Monthly recurring revenue', value: '$428,920', delta: '+12.4%', tone: 'good' },
  { label: 'Open invoices', value: '$83,110', delta: '-4.1%', tone: 'warn' },
  { label: 'Failed payments', value: '17', delta: '+3', tone: 'bad' },
  { label: 'Net retention', value: '118%', delta: '+2.8%', tone: 'good' },
];

export const activity = [
  { text: 'Northwind Ltd paid invoice #1032', time: '2 min ago', status: 'success' },
  { text: 'Webhook replay flagged for payment_intent.succeeded', time: '14 min ago', status: 'warning' },
  { text: 'Support impersonation link created for customer success', time: '28 min ago', status: 'neutral' },
  { text: 'Quarterly revenue report exported by finance', time: '1 hr ago', status: 'neutral' },
  { text: 'Refund request requires manual review', time: '2 hr ago', status: 'danger' },
];

export const mockInvoices = [
  { id: 1, customer_email: 'ops@northwind.test', amount_cents: 92000, currency: 'USD', status: 'open', notes: 'Annual subscription renewal' },
  { id: 2, customer_email: 'finance@globex.test', amount_cents: 241000, currency: 'USD', status: 'paid', notes: 'Enterprise usage add-on' },
  { id: 3, customer_email: 'billing@initech.test', amount_cents: 41750, currency: 'USD', status: 'past_due', notes: 'Manual collection required' },
  { id: 4, customer_email: 'ap@umbrella.test', amount_cents: 127800, currency: 'USD', status: 'open', notes: 'Security review package' },
];

export const mockPayments = [
  { id: 'pay_1001', customer: 'Northwind Ltd', amount: '$920.00', method: 'card', status: 'requires_capture' },
  { id: 'pay_1002', customer: 'Globex', amount: '$2,410.00', method: 'ach', status: 'settled' },
  { id: 'pay_1003', customer: 'Initech', amount: '$417.50', method: 'card', status: 'failed' },
  { id: 'pay_1004', customer: 'Umbrella Corp', amount: '$1,278.00', method: 'wire', status: 'pending' },
];

export const riskSignals = [
  { title: 'Webhook drift', description: 'Stripe events received without matching invoice update', level: 'Medium' },
  { title: 'Tenant mismatch', description: 'Report export includes records from another tenant in debug dataset', level: 'High' },
  { title: 'Refund velocity', description: 'Multiple refunds requested against the same settled payment', level: 'High' },
  { title: 'Attachment volume', description: 'Large HTML attachment uploaded by a customer operator', level: 'Low' },
];
