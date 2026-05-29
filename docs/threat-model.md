# Threat Model

## Assets

- Tenant invoices and customer PII
- Payment records and refund state
- Admin controls and tenant configuration
- Webhook event integrity
- Uploaded attachments
- Report exports and financial summaries

## Trust boundaries

- Public browser to API
- Authenticated tenant user to shared application backend
- Support user to customer tenants
- External payment provider to webhook endpoint
- Uploaded file storage to application process
- GitHub pull request to CI runner

## Important attacker profiles

- Authenticated user from another tenant
- Low-privilege support user
- External unauthenticated attacker
- Malicious pull request contributor
- Partner integration sending malformed payloads

## Security expectations

Every tenant-owned resource must be scoped by tenant ID and authorization policy. State-changing operations must require POST/PUT/PATCH/DELETE, CSRF-like protection where browser credentials are used, and server-side authorization checks. Webhooks must verify signatures and handle idempotency before side effects.
