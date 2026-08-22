# Pengujian & Acceptance

## Functional gates

Ticket intake, workflow, lock, retry, SIEM retrieval, privacy pipeline, AI schema, Telegram, viewer, manual reconciliation, dan Auto-FP.

## Safety gates

No-action pada SHADOW, no-SIEM/no-AI pada intake-only, privacy blocker, wrong UUID/hash, candidate expiry, circuit breaker, rate limit, dan partial recovery.

## Distribution gates

- Active source scan: PASS
- Installer ZIP scan: PASS
- Secret findings: 0
- Generated installer compile: PASS
- Installed TUI compile: PASS
- Custom-root simulation: PASS
- Extracted installer compile: PASS
- Internal checksums: PASS
- ZIP integrity: PASS

## Fresh-install acceptance

```text
WSL Ubuntu 26.04 LTS
Default-root installation  : PASS
Default-root autodetection : PASS
Explicit --root            : PASS
Custom-root installation   : PASS
Custom-root autodetection  : PASS
Interactive TUI startup    : PASS
```

Full Installer v5.27.0-r2 hanya boleh dipublikasikan menggunakan artifact final dan SHA-256 final yang sama.
