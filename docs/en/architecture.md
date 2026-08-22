# Architecture

## Main components

### Control plane

- **Manager/TUI**: selection-first operations for runtime, services, features, updates, backup, rollback, diagnostics, viewers, maintenance, and installer builds.
- **SocMaster**: active/standby slot and worker lifecycle management.
- **Feature Control**: configured/effective state, profiles, revisions, dependency reasons, and configuration hashes.
- **Health collectors**: correlate state files, PIDs, processes, tmux, ports, systemd, heartbeats, and databases.

### Data plane

- **JiraClient**: search, assignment, transitions, comments, and live-state verification.
- **SiemClient**: evidence retrieval, alert identity binding, and lifecycle action.
- **TicketProcessor**: orchestration, privacy, AI, policy, notification, and result state.
- **PrivacyManager**: deterministic sanitization, residual validation, and privacy decisions.
- **Auto-FP / manual reconciler**: separate action engines with scopes and guardrails.

## Persistent state

```text
<root>/
├── current -> releases/5.27.0
├── releases/5.27.0/
├── manager/
├── shared/
│   ├── control/
│   ├── logs/
│   ├── audit_logs/
│   ├── workers/
│   └── backups/
├── .venv/
└── .installation-root
```

`current` is switched atomically. `.installation-root` helps the launcher resolve the actual root. Persistent state must not be included in public installers.

## Trust boundaries

1. Raw SIEM evidence remains local.
2. Deterministic sanitization runs before external AI.
3. Local AI detects residuals.
4. The privacy gate blocks unsafe payloads.
5. Gemini receives only approved sanitized payloads.
6. The action gate verifies candidates and live state before Jira/SIEM changes.
