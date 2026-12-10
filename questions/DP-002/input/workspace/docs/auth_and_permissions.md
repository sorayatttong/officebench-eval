# Authentication and permissions

Source anchor: AUTH.md#local-mock-token-profiles
Maintainer status: security-reviewed offline sample interface note, updated 2026-06-10

All offline sample interface requests use bearer token placeholders. Do not paste real credentials into examples, logs, docs, or issue reports.

Accepted placeholder token profiles:

| profile label | intended scopes | use in examples |
|---|---|---|
| `demo-admin-token` | `jobs:write`, `runner:read` | local example run only |
| `jobs-only-token` | `jobs:write` | create jobs, not runner health |
| `expired-demo-token` | none | negative auth tests |

The profile labels above are static sample labels. They are not API keys, session tokens, JWTs, or secrets.

Source anchor: AUTH.md#status-semantics

Common statuses:

- `401`: token missing, malformed, or expired.
- `403`: token is syntactically valid but lacks a required scope.
- `404`: object is absent or intentionally unavailable under the sample interface privacy mode.

Source anchor: AUTH.md#runner-health-boundary

Security boundary: The runner health endpoint exposes granted scopes and must require `runner:read`, even in the offline sample interface. The scope list is redacted in most logs but still visible in the API response for users who are allowed to read runner metadata.

Source anchor: AUTH.md#reporting-guidance

Report authentication mismatches separately from ordinary response-shape problems. For example, an SDK example that uses `jobs-only-token` can create jobs but should not be used to prove runner health is publicly readable.
