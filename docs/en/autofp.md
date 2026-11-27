# Playbooks, Auto-FP & Reconciliation

## Automated Playbook Engine (v5.32.0)

Deterministic token-saving engine for recurring, verified False Positive alert patterns:

- **Fail-closed evaluation order**: Evaluates `blockers` first, requires every `all_of` technical condition to match, and scores `supporting` conditions against `min_confidence` (default `0.90`).
- **Candidate lifecycle**: Rules mined from sanitized audits are stored as inactive `CANDIDATE` entries (`enabled=false`) in `shared/playbooks/playbooks.json` until explicitly approved by an operator.
- **Execution audit trail**: Every definition change and runtime evaluation is logged with non-reversible payload SHA-256 fingerprints.

## Background Auto-FP

Supports progressive `DISABLED`, `SHADOW`, `APPROVAL`, `LIMITED`, and `GLOBAL` modes with per-ticket identity binding, hourly/daily caps, and fail-closed circuit breakers.

## Human Disposition Auto-Reconcile

Reconciles analyst disposition statuses (`False Incident`, `False Positive`, `Valid Threat`, `Valid Incident`) by closing the SIEM alert first, verifying SIEM closure with bounded retry backoff, and transitioning Jira to `Done`—fully supporting tickets with an empty Analysis Result field under `FULL_AUTOMATION`.
