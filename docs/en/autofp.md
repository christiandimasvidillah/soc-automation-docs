# Auto-FP & Reconciliation

## Background Auto-FP modes

`DISABLED`, `SHADOW`, `APPROVAL`, `LIMITED`, and `GLOBAL` progressively increase action capability.

## Candidate binding

Ticket key, alert UUID, raw-evidence SHA-256, rule identity, timestamps, TTL, configuration revision, verdict, blockers, attempts, and idempotency state.

## Action gate

Verify expiry, UUID/hash, Jira live state, allowlists, rule scope, risk, evidence, circuit breaker, and rate limit; execute and verify Jira; execute and verify SIEM; write immutable audit.

## Manual reconciliation

Processes manually marked False Incident tickets. Partial failures are stored so recovery repeats only the failed component.
