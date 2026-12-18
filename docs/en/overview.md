# System Overview

## Purpose

SOC Automation (**v1.4.3** · `epoch: 2` · *General Availability / GA* · *Gemini · Antigravity Edition* · *Architected by Dimas Vidillah Christian*) accelerates Jira ticket intake and triage (protected by the Option A unified strict assignee guard across intake, disposition, and Auto-FP), retrieves SIEM alert evidence, enforces deterministic **Zero-Standing-Raw** privacy sanitization, evaluates the **Playbook Engine, Autonomous Non-AI Miner & Jira FP Backfill (`auto_miner.py`, `jira_fp_backfill.py`, `soc-playbook-miner.service`)** and **Cloud Collaboration Allowlist** (`cloud_collab_allowlist`) for quota-saving False Positive finalization, runs controlled Gemini AI fallback analysis with 24-hour persistent `404` model auto-quarantine (`shared/gemini_model_quarantine.json`, `0600`), hidden-input `GEMINI_API_KEY` rotation and live model/quota readiness probes, dispatches privacy-safe **Telegram** notifications, interactive playbook approvals, and Remote Control Panel (`TELEGRAM_TOPIC_*`, `TELEGRAM_APPROVER_USER_IDS`, `soc-control-bot` with live `jira_assignee_takeover` guard), and renders a localhost-only **SIEM Security Operations Console (`127.0.0.1:8765`, pure read-only)**.

## Core components

- Jira as the ticket and workflow authority (`JIRA_DOMAIN` and `JIRA_PROJECT_KEY` strictly required from `shared/.env`).
- Elastic/Kibana as the SIEM alert source (`SIEM_API_BASE_URL` strictly required from `shared/.env`).
- Deterministic Python privacy sanitization & **Zero-Standing-Raw Vault** producing `safe_payload`.
- Local AI exclusively for sensitive-path discovery (never sanitization).
- **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) and **`cloud_collab_allowlist.py`** (*Google Workspace Drive* & *SharePoint/OneDrive*) for deterministic token-saving evaluation over `safe_payload` with *blockers-first* (fail-closed) checks and `confidence_score`.
- Gemini cloud analysis as fallback after privacy approval, paired with `gemini_key_manager.py` for atomic `0600` key rotation, live model readiness probing, and 24-hour persistent `404` model auto-quarantine (`shared/gemini_model_quarantine.json`, `0600`).
- SQLite for leases, retries, cooldowns, completion tracking, and idempotency.
- SocMaster blue/green worker supervision inside the `soc-antigravity` `tmux` session.
- **Anti-Lag Split-Pane 7-Hub Control TUI `1.4.3` (`soc_automation/tui/`)** with Persistent Telemetry Header Bar (`TUI v1.4.3 | Runtime v...`), `7.5s` TTL cache, **All-in-One Config Center (`0600`)**, *Error Inspector + Sanitized `clip.exe` Copy*, *Storage Lifecycle*, stdlib `.env` fallback without `python-dotenv`, and Windows Native Launcher (`scripts/install_windows_launcher.ps1`).
- **Local SIEM Security Operations Console (`127.0.0.1:8765`)** featuring a full-viewport obsidian dark shell (6 views with *Left Rail* labeled `Console v1.4.3 | Runtime ...`, local-first `viewer_static` resolution, *Global Query/Time Bar*, 12-column SVG charts, paginated `15/25/50` tables, *Right Flyout Inspector*, strictly read-only `0-write` to `SOC_ROOT`), paired with official bilingual documentation on GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`).

## Per-ticket outcomes

- **Explicit, safe False Positive (Playbook, Cloud Collab Allowlist, or AI)**: Gemini is bypassed whenever an active Playbook fully matches (`confidence >= min_confidence`, default `0.90`, zero blockers) and passes `_classify_fp_decision()`. The `FALSE POSITIVE:` verdict is written to the Jira Analysis Result field, the ticket transitions `False Incident → Done`, the SIEM alert is closed, and a Telegram notification is sent.
- **`MANUAL REVIEW REQUIRED` (from Playbook, AI, feature policy, or safety-gate rejection)**: The pipeline **does not write or update** the Jira Analysis Result custom field, leaves the ticket in `Waiting for User Confirmation`, and sends the output-sanitized explanation via Telegram notification only.
- **AI/SIEM OFF (Intake-only)**: Intake completes, the ticket remains in `Waiting for User Confirmation`, and Telegram is notified with zero SIEM retrieval or AI calls.
