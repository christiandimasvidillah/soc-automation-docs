# Version History

## v5.33.3 | Manager/TUI v1.32.3 — Gemini · Antigravity Patch

- Adds **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING`)** across `feature_control.py`, TUI **v1.32.3** (`[F] Feature Control Center`), and `socctl.py mode {status,idle,resume}` so workers stay online and `healthy`/`ready` for live diagnostics and hot-reload while silencing all Jira, SIEM, Telegram, `playbook_engine`, `autofp`, and `reconcile` mutations.
- Atomically records the prior active profile (`0600` `last_active_profile.json`) for one-step restoration via `resume`.

## v5.33.2 | Manager/TUI v1.32.2 — Gemini · Antigravity Patch

- Adds **Offline / Stopped-Safe Deploy Mode** (`deploy_manager.py`, `maintenance_readiness.py`, `socctl.py deploy` / `restart --if-running`) so runtime and Manager/TUI upgrades execute atomically (`0600` pre-deploy backup + `py_compile` + atomic `current` switch + offline auto-rollback) while services are stopped, while preserving `in_flight == 0` safety and supervised graceful restarts when services are running.
- Upgrades `Apply Manager/TUI update` in TUI **v1.32.2 (`Gemini · Antigravity`)** to stage, `py_compile`, back up (`0600` `.before-*`), and atomically replace all allowlisted manager scripts in `manifest.json`.

## v5.33.1 | Manager/TUI v1.32.1 — Gemini · Antigravity Patch

- Fixes the **Live Gemini Readiness Probe (`socctl.py gemini probe --generate`)** in `gemini_key_manager.py` so reasoning-class models (`gemini-4-hydrogen`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon`, `gemini-3.1-pro-preview`, `gemini-pro-latest`) receive `max_output_tokens=1024` (`256` for Flash), a `60s` timeout, and minimal `thinking_config` (`LOW` / `MINIMAL` when supported by `google-genai`), preventing internal thinking tokens from exhausting the output cap so healthy models report `READY` rather than `EMPTY_RESPONSE`.
- Adds single-pass safe fallbacks when `thinking_config` is rejected or `finish_reason=MAX_TOKENS` occurs while never retrying `429`/`503`/`404`/`401` states, and aligns Manager/TUI to **v1.32.1 (`Gemini · Antigravity`)**.

## v5.33.0 | Manager/TUI v1.32.0 — Gemini · Antigravity Upgrade

- Adds **Safe Hidden-Input `GEMINI_API_KEY` Rotation** (`gemini_key_manager.py`, `socctl.py gemini set-key`) with `getpass`/`--stdin` hidden input, strict format validation & optional fail-closed live `--verify` prior to disk mutation, atomic `0600` `shared/.env` persistence (`fcntl.flock` + `fsync` + `os.replace`), immediate `resolve_live_gemini_api_key()` hot-reload, and 12-hex SHA-256 fingerprint-only audit trails (`secrets_disclosed: false`).
- Adds **Live Gemini Model & Quota Readiness Probes** (`socctl.py gemini status` / `probe [--generate]`) for zero-token `models.list()` discovery and minimal 4-token readiness classification (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`) hardened by `redact_secrets()`.
- Upgrades Manager/TUI to **v1.32.0 (`Gemini · Antigravity`)** with **Gemini API & Model Center** under both `[F] Feature Control Center` and `[6] Diagnostics`, plus non-secret `key_fingerprint` reporting in `ai_health.py`.

## v5.32.0 | Manager/TUI v1.31.0 — Gemini · Antigravity Upgrade

- Introduces the **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) over `safe_payload` (*blockers-first* evaluation, `confidence_score >= min_confidence`, atomic `fcntl.flock` store, execution audit trail, and inactive `CANDIDATE` mining from `*_sanitized.json`).
- Updates **`MANUAL REVIEW REQUIRED`** handling so the Jira Analysis Result custom field is never written or updated, keeping tickets in `Waiting for User Confirmation` and delivering sanitized summaries via Telegram only.
- Enables seamless `FULL_AUTOMATION` auto-closure (`False Incident → Done` plus SIEM alert closure) even when the Jira Analysis Result field is empty, while preserving `STATUS_ASSIGNEE_CONFIRMED` and all fail-closed safety gates.
- Hardens authoritative `shared/.env` credential loading (`override=True`), runtime `GEMINI_API_KEY` hot-reload, and tiered Gemini reasoning-to-Flash model rotation.
- Upgrades Manager/TUI to **v1.31.0 (`Gemini · Antigravity`)** with `[P] Playbook Engine Center` and `socctl.py playbook` CLI commands.

## v5.31.0–v5.31.6

Human Disposition Auto-Reconcile refinements, parallel worker bounds, *retry latest only* policy, string-based SIEM status parsing, and terminal-stage observability filtering.

## v5.29.0–v5.30.1

SOC Learning Store phases 1 & 2 and read-only Jira changelog analyst decision synchronization.

## v5.27.0-r2 — Portable Full Installation Release

- Runtime v5.27.0 and Manager/TUI v1.27.11.
- Root-aware launcher, `.installation-root` metadata, custom-root simulation, and internal checksum verification.

## v5.26.x–v5.27.0

Bilingual operations manual foundation, GitHub Pages portfolio edition, and builder/scanner hardening.

## v5.17–v5.25.x

Unified Feature & AI Control Center, external sharing allowlists, SMB evidence correlation, Controlled/Background Auto-FP, Start ALL, and Graceful Stop ALL.
