# Keamanan & Hardening

## Credential

Tidak disimpan di Git, docs publik, screenshot, logs, package, atau acceptance report. Gunakan permission minimum dan rotasi segera bila terpapar.

## Data handling

Raw SIEM tetap lokal. Sanitizer deterministik berjalan sebelum external AI. Local AI mencari residual. Privacy gate fail closed. Audit tidak menyimpan raw secret.

## Action safety

Identity binding, live-state verification, allowlist, blockers, evidence completeness, rate limit, circuit breaker, idempotency, dan partial recovery.

## Release safety

Explicit active-file allowlist, obsolete-source exclusion, production-state exclusion, fixture-aware secret scan, generated/extracted compile, manifest, internal/external SHA-256, ZIP integrity, dan fresh-install acceptance.

## Public boundary

Jangan publikasikan endpoint internal, tenant/account ID, JQL produksi, ticket nyata, raw JSON, allowlist operasional, private key, token, database, atau backup.
