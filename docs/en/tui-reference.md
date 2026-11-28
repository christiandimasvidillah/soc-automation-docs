# TUI Reference (v1.32.3 · Gemini · Antigravity)

## General navigation

Use arrow keys or direct shortcuts (`1–9`, `P`, `F`, `H`, `0/Q`) inside an interactive terminal to operate the platform.

## Dashboard (`[1]`)

Displays Runtime (`5.33.3`) and TUI (`1.32.3 · Gemini · Antigravity`) versions, active Blue/Green slot, SocMaster health, workers, background services, feature profile, and Local AI / Gemini status (including non-secret `key_fingerprint`).

## Gemini API & Model Center (`[F]` / `[6] Diagnostics`)

Dedicated surface for Gemini credential management and live model readiness without exposing `shared/.env`:

- **Gemini credential & rotation status**: displays credential state, 12-hex SHA-256 `key_fingerprint`, `shared/.env` `0600` permissions, and tiered model rotation order.
- **Live Gemini model discovery**: executes zero-token `models.list()` checks against configured SOC candidates.
- **Live Gemini quota/readiness probe (`--generate`)**: executes minimal 4-token readiness probes (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`).
- **Update/rotate `GEMINI_API_KEY` (hidden input)** & **Audit history**: rotates keys via masked input (`0600` atomic write + hot-reload) and reviews fingerprint-only rotation audit entries.

```bash
python3 manager/socctl.py --root ~/SOC-Automation gemini status
python3 manager/socctl.py --root ~/SOC-Automation gemini probe --generate --max-models 4
python3 manager/socctl.py --root ~/SOC-Automation gemini set-key --verify --restart-workers
python3 manager/socctl.py --root ~/SOC-Automation gemini audit
```

## Playbook Engine Center (`[P]`)

Dedicated control surface for the token-saving **Automated Playbook Engine**:

- Engine status and effective `playbook_engine` flag state.
- Full playbook list and inactive `CANDIDATE` list.
- Rule definition inspector (`all_of`, `supporting`, `blockers`, `min_confidence`, `rationale`).
- Dry-run evaluation against the built-in synthetic probe alert (`--synthetic`) or a `*_sanitized.json` payload.
- Candidate generation from sanitized audit logs and token-saving metrics (`gemini_calls_avoided`, `runtime_manual_review_jira_skips`).
- Audited `approve`, `enable`, and `disable` lifecycle actions.

## `socctl.py playbook` CLI

```bash
python3 manager/socctl.py --root ~/SOC-Automation playbook status
python3 manager/socctl.py --root ~/SOC-Automation playbook list
python3 manager/socctl.py --root ~/SOC-Automation playbook candidates
python3 manager/socctl.py --root ~/SOC-Automation playbook test --synthetic
python3 manager/socctl.py --root ~/SOC-Automation playbook generate-candidates --source-dir ~/SOC-Automation/shared/audit_logs --tickets TICKET-1,TICKET-2 --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook metrics
```

## Runtime Control, Update Manager, Diagnostics, Maintenance & Feature Control (`[F]`)

Provides worker restart, Blue/Green cutover, Start ALL, Graceful Stop ALL, transactional patch deployment, atomic Manager/TUI updates, release qualification, secret scanning, Safe Full Installer generation, and feature profile management.
