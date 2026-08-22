# Testing & Acceptance

## Functional gates

Ticket intake, workflow, lock, retry, SIEM retrieval, privacy pipeline, AI schema, Telegram, viewers, manual reconciliation, and Auto-FP.

## Safety gates

No actions in SHADOW, no SIEM/AI in intake-only, privacy blockers, wrong UUID/hash, candidate expiry, circuit breakers, rate limits, and partial recovery.

## Distribution gates

Active source scan, installer scan, zero secrets, generated installer compile, installed TUI compile, custom-root simulation, extracted installer compile, internal checksums, and ZIP integrity.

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

Full Installer v5.27.0-r2 must be published using the same final artifact and final SHA-256.
