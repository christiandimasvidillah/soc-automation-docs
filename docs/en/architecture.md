# Architecture

## Main components

### Control plane

- **Manager/TUI (v1.32.0 · Gemini · Antigravity)**: selection-first operations for runtime, services, feature flags, Gemini API & Model Center (hidden-input key rotation & live readiness probes), Playbook Engine Center (`[P]`), transactional updates, backup, rollback, diagnostics, viewers, maintenance, and Full Installer builds.
- **SocMaster & StandbyWorker**: Blue/Green active/standby slot supervision, authoritative `shared/.env` credential loading on worker spawn, heartbeats, and restart budgets.
- **Feature Control**: separates configured choices, effective states, dependency cascades, operating profiles, revisions, and configuration hashes.
- **Health collectors**: correlate state files, PIDs, processes, tmux sessions, ports, systemd user units, heartbeats, and SQLite integrity.

### Data plane

- **JiraClient**: JQL search, assignment, workflow transitions, verified False Positive field updates, and live-state verification.
- **SiemClient**: evidence retrieval, multi-format Alert ID extraction, alert closure, and post-close verification.
- **TicketProcessor**: pipeline orchestration, privacy enforcement, Sharing Allowlist evaluation, deterministic **Automated Playbook Engine** evaluation, tiered **Gemini** model rotation, output privacy filtering, and notifications.
- **PlaybookEngine & PlaybookStore**: deterministic *blockers-first* rule evaluation strictly over `safe_payload`, backed by an atomic `fcntl.flock` + `os.replace` store and inactive `CANDIDATE` mining from sanitized audits.
- **PrivacyManager**: deterministic sanitization, Local AI residual detection, and fail-closed privacy gate decisions.
- **Human Disposition Auto-Reconcile & Auto-FP**: automated Jira (`False Incident → Done`) and SIEM closure engine integrated into `FULL_AUTOMATION`, supporting tickets whose Jira Analysis Result field is empty.

## Persistent state

```text
<root>/
├── current -> releases/v5.33.0
├── releases/v5.33.0/
├── manager/
├── shared/
│   ├── control/
│   ├── playbooks/
│   ├── logs/
│   ├── audit_logs/
│   ├── workers/
│   └── backups/
├── .venv/
└── .installation-root
```

`current` is switched atomically. `.installation-root` allows the launcher to resolve custom installation roots reliably. Persistent state is never included in public installer packages.

## Trust boundaries

1. Raw SIEM evidence remains strictly within local storage boundaries.
2. Deterministic sanitization runs prior to Playbook evaluation or external AI calls.
3. Local AI detects residual sensitive values locally.
4. The privacy gate blocks any payload with remaining sensitive residuals.
5. Both the Playbook Engine and Gemini receive only approved `safe_payload` data.
6. Every verdict passes through `sanitize_ai_output()` and `_classify_fp_decision()` before Jira/SIEM actions or Telegram delivery.
