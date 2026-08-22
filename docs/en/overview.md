# Portfolio Overview

SOC Automation is a cybersecurity automation portfolio project combining SOC operations, workflow engineering, privacy engineering, AI safety, observability, and secure release engineering.

## Objectives

- Reduce repetitive triage work.
- Keep Jira and SIEM workflows consistent.
- Prevent sensitive raw evidence from being sent directly to external AI.
- Prevent duplicate processing through persistent locks and idempotency.
- Provide traceable decisions through audit and history.
- Make updates, rollback, and installer distribution reproducible.

## Design principles

### Fail closed

Query failures, ambiguous identity, blocked privacy gates, expired candidates, or inconsistent live state result in manual review.

### Deterministic first

Python performs primary sanitization. Local AI only searches for residual sensitive data.

### Operator controlled

Profiles, features, action modes, updates, backups, rollback, diagnostics, and installer builds are managed through the TUI.

### Observable and auditable

Master, workers, services, queues, ticket stages, providers, modes, circuit breakers, logs, audit, and history are inspectable.

## Demonstrated skills

Python, Linux/WSL, curses TUI, REST APIs, Jira, SIEM, Local AI, Gemini, SQLite, background services, tmux, systemd user services, blue/green operations, privacy gates, secure package distribution, GitHub Pages, GitHub Releases, and bilingual documentation.
