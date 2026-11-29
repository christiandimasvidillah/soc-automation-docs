# Complete TUI Reference (v0.4.0 · Gemini · Antigravity Edition)

## Header Identity, `tmux` Session, & Unified Versioning

SOC Control TUI **0.4.0** (`epoch: 2`) carries the **Gemini · Antigravity Edition** (*Architected by Dimas Vidillah Christian*) identity under a single unified semantic version shared across Runtime and `socctl.py`, while preserving cross-epoch upgrade and rollback compatibility with the stable **5.33.3** line. Supervision runs inside the **`soc-antigravity`** `tmux` session and automatically cleans up any legacy `soc-bot` session on start or stop.

## Dashboard

Displays the unified version (`v0.4.0 · Gemini · Antigravity Edition`), active slot, SocMaster, blue/green workers, PIDs, heartbeats, Status Web Viewer (`:8765`), feature profile/revision, Local AI, and Gemini status in read-only mode. **`[7] Viewer & Documentation`** and **`[H]`** expose Status Web Viewer controls alongside the official GitHub Pages documentation URL (`https://christiandimasvidillah.github.io/soc-automation-docs/`).

## Playbook Engine Center (`[P]` / Diagnostics / Maintenance)

Operational hub for the token-saving **Automated Playbook Engine**:

- **Show Playbook Engine status & feature flag**: Shows counts (`ACTIVE`, `CANDIDATE`, `DISABLED`), `active_usable`, and effective `playbook_engine` flag state.
- **List all playbooks / List candidate playbooks**: Lists all stored playbooks or filters inactive `CANDIDATE` rules.
- **Inspect playbook definition**: Displays full JSON conditions (`all_of`, `supporting`), `blockers`, `min_confidence`, and `rationale`.
- **Run synthetic / sanitized evaluation test**: Dry-runs playbooks against the built-in synthetic probe alert (`--synthetic`) or a `*_sanitized.json` file (strictly rejecting `*_raw.json`, `.env`, `*.sqlite3`, `*.db`).
- **Generate candidates from sanitized audits**: Mines recurring benign technical fields from `*_sanitized.json` for verified False Positive tickets and saves rules as inactive `CANDIDATE` entries.
- **Token-saving & AI-skip metrics summary**: Reports `gemini_calls_avoided`, `auto_closed_by_playbook`, `near_miss_by_playbook`, and runtime event counters (`runtime_token_saving_skips`, `runtime_manual_review_jira_skips`).
- **Approve / enable / disable playbook**: Audited lifecycle transitions with explicit operator confirmation.

## `socctl.py` CLI

Alongside `status`, `restart`, `stop`, `privacy`, and `mode`, `socctl.py` supports:

```bash
python3 manager/socctl.py --root ~/SOC-Automation docs
python3 manager/socctl.py --root ~/SOC-Automation privacy status
python3 manager/socctl.py --root ~/SOC-Automation playbook status
python3 manager/socctl.py --root ~/SOC-Automation playbook list
python3 manager/socctl.py --root ~/SOC-Automation playbook candidates
python3 manager/socctl.py --root ~/SOC-Automation playbook test --synthetic
python3 manager/socctl.py --root ~/SOC-Automation playbook generate-candidates --source-dir ~/SOC-Automation/shared/audit_logs/sanitized --tickets SOC-1,SOC-2 --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook metrics
python3 manager/socctl.py --root ~/SOC-Automation gemini status
python3 manager/socctl.py --root ~/SOC-Automation gemini probe --generate --max-models 5
python3 manager/socctl.py --root ~/SOC-Automation gemini set-key --verify
python3 manager/socctl.py --root ~/SOC-Automation gemini audit
```

## Gemini API & Model Center (`[F]` Feature Control Center & `[6]` Diagnostics)

Provides non-secret credential fingerprint status, zero-token live text-model discovery, minimal priority-model quota readiness probing (`READY` / `429` / `503`), masked/hidden `GEMINI_API_KEY` rotation (saved atomically with `0600` mode to `shared/.env` + hot-reload), and key rotation audit history.

## Runtime Control, Update Manager, Diagnostics, Viewers, Release & Maintenance

- **Runtime Control**: Restart Active Worker, Stop Automation, Cut Over to Standby, Start All (`soc-antigravity`), Graceful Stop All.
- **Update Manager**: Maintenance readiness, Dry-run/Apply Release Patch, Apply Manager/TUI Update, Backup & Verification, Release Qualification Gate.
- **Feature Control Center (`[F]`)**: Manages operating profiles (including `IDLE_NON_MUTATING`), individual toggles including `playbook_engine`, and Playbook token-saving metrics.
