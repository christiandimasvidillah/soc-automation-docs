# Security & Hardening

## Credentials

Never store credentials in Git, public docs, screenshots, logs, packages, or acceptance reports. Enforce `0600` permissions and rotate keys via hidden input (`socctl.py gemini set-key` or masked TUI v1.32.3 prompts); raw CLI key arguments are rejected, `shared/.env` updates use atomic `fcntl.flock` + `fsync` + `os.replace`, diagnostic error strings pass through `redact_secrets()`, and rotation audit entries record only 12-hex SHA-256 fingerprints (`secrets_disclosed: false`).

## Data handling

Raw SIEM evidence remains local. Deterministic sanitization precedes external AI. Local AI detects residuals. The privacy gate fails closed. Audit avoids raw secrets.

## Action safety

Identity binding, live-state verification, allowlists, blockers, evidence completeness, rate limits, circuit breakers, idempotency, and partial recovery.

## Release safety

Explicit allowlists, obsolete-source and production-state exclusion, fixture-aware secret scans, generated/extracted compilation, manifests, internal/external SHA-256, ZIP integrity, and fresh-install acceptance.

## Public boundary

Do not publish internal endpoints, tenant/account IDs, production JQL, real tickets, raw JSON, operational allowlists, private keys, tokens, databases, or backups.
