# Version History

## 1.4.3 — Gemini · Antigravity Edition (Patch Release · Targeted Assignee Takeover Allowlist & Telegram Control)
Adds customizable **Targeted Assignee Takeover Allowlists** (`soc_automation/takeover_policy.py`, `jira_client.py`, `worker_manager.py`, `autofp_service.py`) manageable via TUI Hub `[2]`, `socctl.py takeover`, and Telegram (`/takeover {status,set,on,off,clear,statuses}` plus the `Target Takeover` button), restricting automated takeovers to configured target assignees and active statuses (`Open`, `L1 Analysis`, `Waiting for User Confirmation`, `Waiting`), and hard-blocking `Done` and disposition statuses across Layer-1 & Layer-2 guards.

## 1.4.2 — Gemini · Antigravity Edition (Hotfix · Shift Scheduler Auto-Start & Soft-Idle Signatures)
Fixes `START_ALL_failed:TypeError` in `soc_automation/shift_scheduler.py` (`_default_start_stack`) by passing `sync_first=True, enable_autostart=True` instead of `sync=True` to `stack_control.start_all()`, aligns `SOFT_IDLE` callbacks with `FeatureControl.enter_idle_mode()` and `resume_active_mode()`, and adds a real-signature contract regression suite (`tests/test_v142_shift_scheduler_stack_signature.py`).

## 1.4.1 — Gemini · Antigravity Edition (Patch Release · TUI Shift Scheduler Menu & Atomic CSV Import)
Adds the interactive **Shift Scheduler & CSV Schedule Import** submenu under TUI Hub `[2]` (`soc_automation/tui/hubs.py`) alongside `socctl.py schedule import --file <path> --mode {merge,replace} [--dry-run]`, supporting automatic Windows Explorer *Copy as path* normalization (`"D:\..."` → `/mnt/d/...`), fail-closed CSV row validation prior to production writes, chronological deduplicated **`merge`** for monthly schedule rollovers, automatic `0600` backups under `shared/backups/`, and atomic `0600` updates to `shared/shift_schedule.csv`.

## 1.4.0 — Gemini · Antigravity Edition (Minor Release · Automated Shift Scheduler & Post-Shift Hook)
Adds stdlib-only `soc_automation/shift_scheduler.py` and `socctl.py schedule` driven by `shared/shift_schedule.csv` for edge-triggered shift start (`lead_in_minutes=5`) and off-shift transitions (`HARD_STOP` via `stop-all --disable-autostart` or `SOFT_IDLE` via `mode idle`, `grace_drain_minutes=15`, respecting manual overrides and back-to-back shifts), `systemd --user` 1-minute timer orchestration (`soc-shift-scheduler.timer`), a decoupled optional post-shift hook (`+20m`) for external post-shift workflows, and strictly read-only (`0-write`, CSP-clean) schedule observability across `/api/schedule`, the Web SIEM Console Health view, and the Telegram Control Panel (`soc-control-bot`).

## 1.3.0 — Gemini · Antigravity Edition (Minor Release · Unified Regression Suite, Gemini 404 Quarantine Observability & 3-Repo Release Orchestrator)
Adds stdlib-only `scripts/run_regression_suite.py` alongside `socctl.py verify` and optional `socctl.py deploy --verify` pre-deploy verification combining milestone regression suites (`fast`/`core`/`all`), `release_qualification_gate.py`, and `--scan-only` secret scanning into a single JSON report; surfaces strictly read-only (`0-write`, CSP-clean) 24-hour Gemini 404 quarantine telemetry (active count and remaining TTL) directly inside the Telegram Control Panel (`soc-control-bot`) and the Web SIEM Console Health view (`127.0.0.1:8765`); and introduces `scripts/release_orchestrator.py` to automate 3-package builds, `--scan-package` security scans, `updates/applied/` patch restoration with `SHA256SUMS` validation, and mandatory 3-repository GitHub synchronization audits.

## 1.2.0 — Gemini · Antigravity Edition (Minor Release · 24h Gemini 404 Auto-Quarantine & Option A Unified Strict Assignee Guard)
Adds persistent 24-hour (`86400`s) auto-quarantine for Gemini models returning `404` / `NOT_FOUND` in `gemini_manager.py` (persisted atomically at mode `0600` in `<SOC_ROOT>/shared/gemini_model_quarantine.json`, auto-expiring at `time.time() >= expires_at`, excluded from `_discover_models()` and `_ordered_usable_models()`, surfaced in `get_rotation_snapshot()` and strictly `0-write` `ai_health.snapshot(..., read_only=True)`, and emitting 1x sanitized `GEMINI_MODEL_QUARANTINED_404` alert via `OperationalAlertManager` with `model` and `quarantine_hours=24`); and unifies the Option A strict assignee guard across all processing paths (`is_owned_by_other_analyst` and `is_assignee_takeover_allowed` in `jira_client.py`, enforced ahead of `disposition_statuses` in `worker_manager.py` across Open, L1 Analysis, Waiting, `False Incident`, `False Positive`, `Valid Threat`, and `Valid Incident`, and enforced in `autofp_service.poll_once()` with `fields=['key', 'status', 'assignee']` to skip analyst-owned `Waiting` items whenever `jira_assignee_takeover=OFF`).

## 1.1.0 — Gemini · Antigravity Edition (Minor Release · Assignee Takeover Toggle, Unified Shift Auto-Start & Telegram Control Panel v3.3)
Adds the `jira_assignee_takeover` feature flag (default `OFF`) in `feature_control.py` backed by a 2-layer race-safe guard (`worker_manager.py` & `jira_client.py`) so Jira tickets already assigned to another analyst are skipped automatically unless explicitly toggled `ON` from TUI Hub 2 or Telegram Control Panel without restarting services; aligns `Start All` and `Restart All` across TUI, `socctl` CLI, and Telegram Control Panel to automatically enable `systemd --user` auto-start (`ALL_ENABLED`) while `Stop All` disables auto-start (`ALL_DISABLED`) for clean Off-Shift posture; consolidates `scripts/soc_control_bot.py` into the main repository with a mobile-friendly `4 × 2` inline grid, live `Takeover: ON/OFF` toggle, direct `socctl.py stack` execution, `httpx` secret-log suppression, and `systemd`-state-aware Watchdog alerts (silent during `OFF_SHIFT`, single alert on crash or OOM); and removes retired `gemini-4-argon` (`404 NOT_FOUND`) from the fallback rotation list so all 18 configured models remain `AVAILABLE`.

## 1.0.9 — Gemini · Antigravity Edition (GA Patch · Stack Health Watchdog, Read-Only Web Stack Telemetry & TUI Polish)
Fixes the TUI viewer row-2 subtitle overlap (`app.py`), surfaces strictly read-only **Unified Stack Control** telemetry (`/api/stack` and `/api/services`) as a CSP-clean Health summary card in the Web SIEM Console (`127.0.0.1:8765`), introduces the Off-Shift-aware **Stack Health Watchdog** (`soc_automation/stack_watchdog.py`, `socctl.py stack watchdog`, and TUI Hub 2) with sanitized `TELEGRAM_TOPIC_OPS_HEALTH` alerts for unexpected downtime or `NRestarts` loops, adds stdlib-only `scripts/run_regression_suite.py` and `scripts/release_orchestrator.py`, and fixes `build_full_local_installer.py --output` to handle both `.zip` file and directory targets.

## 1.0.8 — Gemini · Antigravity Edition (GA Patch · Unified Stack Control & Hardened WSL2 Keep-Alive)
Introduces **Unified Stack Control** (`soc_automation/stack_control.py`, `socctl.py stack {status,start-all,stop-all,restart-all,enable-all,disable-all,sync-units,service}`, and the Hub 2 single-pane TUI menu) for managing all `systemd --user` services (`soc-master`, `soc-viewer`, `soc-playbook-miner`, `soc-human-disposition-reconcile`, plus optional/legacy visibility), including 1-click **Off-Shift Shutdown (Graceful Stop ALL + Disable Auto-Start)**, single-service control, and live `Linger` + WSL2 keep-alive PID visibility; upgrades `start_all_services.py`, `graceful_stop_all.py`, `socctl.py dashboard stop`, and `service_status.py` for native `systemd --user` supervision; and hardens `install_windows_launcher.ps1` with `--exec /usr/bin/sleep infinity`, automatic default-distro fallback, `tray.log` diagnostics, and an Off-Shift tray menu.

## 1.0.7 — Gemini · Antigravity Edition (GA Patch · Windows Native System Tray & WSL2 Keep-Alive)
Adds the Windows Native System Tray Controller (`soc-tray.ps1` + `wscript.exe` via `install_windows_launcher.ps1`) with background WSL2 keep-alive protection so closing the `soc-tui` terminal window does not trigger WSL2 auto-shutdown, plus right-click actions for Open TUI, Open Web SIEM Console, Start Automation Stack, Check Live Status, and Graceful Stop ALL.

## 1.0.6 — Gemini · Antigravity Edition (GA Patch · 7-Hub TUI Latency Optimization)
Optimizes 7-Hub TUI responsiveness with non-blocking header telemetry refresh, backward-seek log inspection, and incremental live queue rendering.

## 1.0.5 — Gemini · Antigravity Edition (GA Patch · Jira FP Backfill & 12-Rule Host-Agnostic Safe Playbook Mining)
Introduces the **Jira False Positive & Zero-Standing-Raw SIEM Link Backfill** pipeline (`jira_fp_backfill.py`, rate-limited batch `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, Non-AI default `PLAYBOOK_MINER_AI_ASSIST=false`) synchronizing confirmed Jira FP tickets, sanitizing fetched SIEM alerts via `PrivacyManager.prepare_payload(..., persist_zone_b=True)` with `0`-second Zone A leases, persisting sanitized summaries inside `jira_fp_backfill` (`shared/playbook_approval.sqlite3`, mode `0600`), and wiring telemetry into `load_comprehensive_dispositions()`, `approval-status` (`backfill_count`), and `/api/playbooks`; adds strict vendor-locked `allow_system_signed` support in `playbook_engine.py` & `auto_miner.py`, single-user + single-host `twg-upkeep.vbs` isolation, host-agnostic discovery enhancements, `socctl.py playbook {backfill-jira,seed-v105}` commands, and unified **`1.0.5`** parity across Runtime, Manager/TUI, and the strictly read-only Web SIEM Console (`127.0.0.1:8765`).

## 1.0.4 — Gemini · Antigravity Edition (GA Patch · Autonomous Non-AI Playbook Miner & Telegram Approval)
Introduces the scheduled `soc-playbook-miner.service` daemon (default `30 minutes` interval, `PLAYBOOK_MINER_MIN_FP=10`, single-poller `flock` `shared/control/telegram_getupdates.lock`) to mine deterministic 100% Non-AI playbook candidates from Zone B `*_sanitized.json` archives with a 5-layer `0`-TP adversarial gate backed by `shared/playbook_approval.sqlite3` (`0600`); adds 100% interactive Telegram inline approvals (**Aktifkan**, **Ulas Lagi**, **Tolak**) routed to `TELEGRAM_TOPIC_AUTO_CLOSE` (or optional `TELEGRAM_TOPIC_PLAYBOOK_APPROVAL`) with fail-closed `TELEGRAM_APPROVER_USER_IDS` verification, SHA-256 anti-replay nonces, webhook warning, transient `HTTP 409` backoff, and `.env` hot-reload; disables `pb-mined-edc5788f2b` with a `0600` backup, seeds 5 verified-safe candidates into `PENDING_APPROVAL`, and aligns unified **`1.0.4`** versions across Runtime, `socctl.py`, `soc_control_tui.py`, and the strictly read-only Web SIEM Console (`127.0.0.1:8765`).

## 1.0.3 — Gemini · Antigravity Edition (GA Patch · Live Queue Hygiene & Reconciler Telemetry Fix)
Hardens Web SIEM Console **Live Ticket Processing** queue hygiene (`soc_viewer.py`) with strictly read-only (`0-write`) terminal stage/status and dead-PID filtering alongside aligned `active_in_flight` KPIs, fixes `emit_ticket_event()` argument forwarding in `human_analysis_reconciler.py` so completed reconciliations overwrite stale live-state records, separates live-state terminal eviction from 30-day `FAILED` audit retention in `runtime_events.py` and `ticket_history_retention.py`, and eliminates inline `style=` attributes in `viewer_static/index.html` for strict CSP compliance.

## 1.0.2 — Gemini · Antigravity Edition (GA Patch · Model Telemetry & Web Analytics)
Expands default Gemini fallback rotation to 19 active text-analysis models with thread-safe per-ticket tracking (`threading.local()`), displays the active Gemini model in Telegram `Source` notifications (`AI Analysis (Gemini) · <model>`), adds the read-only `/api/ai-models` endpoint with a per-model selector dropdown and SVG outcome charts on the Web SIEM Console, and fixes false `ERROR` log incidents on sanitization categories (`EXCEPTION_ID`/`EXCEPTION_LIST_ID`) in `inspector.py`.

## 1.0.1 — Gemini · Antigravity Edition (GA Patch · Privacy Hardening & Jira/Telegram Formatting)
Hardens privacy sanitization for positional password arguments in `net user` commands (`process.command_line` and `process.args`) while preserving read-only PAM checks and `/domain` flags, cleans Jira `Analysis Result` formatting for Playbook and Shared Allowlist closures to record concise technical rationales without internal IDs or reason codes, adds distinct headers and explicit `Source` labels on Telegram notifications (`AI Analysis (Gemini)`, `Playbook (Non-AI)`, `Shared Allowlist (Non-AI)`), and synchronizes unified `1.0.1` (`epoch: 2`) metadata across runtime, `socctl.py`, and the Web SIEM Console.

## 1.0.0 — Gemini · Antigravity Edition (General Availability · Epoch 2 Unified Release)
Finalizes the **General Availability (`v1.0.0`, `epoch: 2`)** milestone by reversing `viewer_static` directory lookup precedence in `soc_viewer.py` to always prioritize `Path(__file__).resolve().parent / "viewer_static"` before falling back to `SOC_ROOT/current/viewer_static`, standardizing the Web SIEM Console left-rail footer label to **`Console v1.0.0 | Runtime ...`** (with `console_version` on `/api/overview`), adding `test_v100_ga_clean_install_and_upgrade.py` (verifying static precedence, clean-install layout, `v5.33.3` -> `v1.0.0` upgrade, `0600` `.env` permissions, `/usr/bin/python3` execution without virtualenv, and 0 disk writes across all `GET` endpoints), and publishing complete bilingual `v0.0.1` -> `v1.0.0` GA architecture notes plus `v5.33.3` -> `v1.0.0` upgrade guidance.

## 0.9.0 — Gemini · Antigravity Edition (Ground-Up SIEM Console, Pure Read-Only Viewer & Test Suite Modernization · Pre-release)
Fixes the viewer disk-write bug by introducing strict **`read_only=True`** mode across `FeatureControl`, `ai_health`, `soc_status`, `service_status`, `PlaybookStore`, and `StagingVault` (plus SQLite `immutable=1` read-only fallback) so 100% of `GET` endpoints (`/` & `/api/*`) write **0 bytes / 0 `.tmp` files** to `SOC_ROOT` and handle `BrokenPipeError`/`ConnectionResetError` silently; rebuilds the **SIEM Security Operations Console (`127.0.0.1:8765`)** from scratch in Wazuh/Elastic style (full-viewport obsidian shell `100vw x 100vh`, 6-view *Collapsible Left Navigation Rail*, *Global Top Query & Time Bar* `15m`–`All` + Auto-Refresh, 4+ 12-column SVG charts, paginated sortable tables `15/25/50`, and *Right Flyout Inspector* with `[Table View]` & `[Sanitized JSON]`); and modernizes the entire legacy test suite to 100% pass rate alongside a `v0.9.0` soak gate.

## 0.8.0 — Gemini · Antigravity Edition (SIEM Web Dashboard, 100% Non-AI Playbooks & Anti-Lag TUI · Pre-release)
Delivers an anti-lag flicker-free TUI (`7.5s` TTL cache on `TelemetryHeader` & inspector, `[R]` force refresh, `erase() + noutrefresh()/doupdate()`, two-column Split-Pane main menu automatically disabled in `[T]` Plain-Text mode, explicit `TUI v0.8.0 | Runtime v...` header distinction, 100% synced quick keys, and stdlib `.env` fallback in `config.py` without `python-dotenv`); upgrades the localhost-only **SIEM Web Dashboard** (`127.0.0.1:8765` strict loopback & read-only, KPIs + SVG charts, Zone A/A-Q/B Vault hygiene, sanitized incidents, error/warning panel, `socctl.py dashboard` & `[W]` launcher); introduces the **100% Non-AI Deterministic Playbook Pattern Miner (`pattern_miner.py`)** for zero-LLM candidate mining and handling recommendations while preserving all fail-closed safety gates; and verifies **Telegram 4-Topics** (*Triage*, *Auto-Close*, *Privacy/Errors*, *Ops/Health*) routing end-to-end with output sanitization and safe unset-topic fallbacks.

## 0.6.0 — Gemini · Antigravity Edition (Modular 7-Hub TUI, All-in-One Config Center & Windows Native Launcher · Pre-release)
Decomposes monolithic `soc_control_tui.py` into a modular 7-Hub architecture (`soc_automation/tui/`: `theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) with a **Persistent Telemetry Header Bar** and compatible thin entrypoint; adds an **All-in-One `.env` Safe Config Center (`0600`)** supporting 4 Telegram forum topic routes (`TELEGRAM_TOPIC_*`), `RAW_QUARANTINE_TTL_HOURS`, and live **Test Connection** checks; adds an **Error/Warning/Failed Inspector** with a border-free **[T] Plain-Text Mode** and **[C] 1-Click Sanitized Troubleshooting Copy** (`clip.exe` + `0600` fallback); implements **Storage Lifecycle** pruning (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7d, `.jsonl.gz` compression, and SQLite `incremental_vacuum`); and ships `scripts/install_windows_launcher.ps1` (`wt.exe -> wsl.exe -> soc-tui`) plus the **`[W]`** Web Dashboard browser shortcut.

## 0.4.0 — Gemini · Antigravity Edition (Brand Scrub, Docs Viewer Removal & Public Hygiene Gate · Pre-release)
Permanently retires the local **Runtime Documentation Viewer** (`soc_docs_server.py`, `docs_static/`, port `8766`, and `documentation_viewer` feature flag with automatic `feature_flags.json` migration) and directs TUI (`[7]`/`[H]`) and `socctl.py docs` documentation lookups to official GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`); removes all legacy vendor typography remnants and hardcoded organization domain/project/SIEM fallbacks (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, and `SIEM_API_BASE_URL` strictly required fail-closed from `shared/.env`); replaces all legacy vendor cloud-tenant test fixtures with RFC 2606 synthetic domains (`corp.example.invalid`); switches the default `tmux` runtime session to **`soc-antigravity`** (with automatic legacy `soc-bot` cleanup); and modularizes cloud collaboration policy into **`cloud_collab_allowlist`** (*Google Workspace Drive* & *SharePoint/OneDrive*).

## 0.2.0 — Gemini · Antigravity Edition (Zero-Standing-Raw Security Vault · Pre-release)
Implements **3-zone security vault isolation** (`Zone A` `shared/staging/raw_siem/` with `0700`/`0600` `O_EXCL|O_NOFOLLOW` leases wiped at `0` seconds inside `try/finally` + startup and `300s` periodic orphan crash sweeps; isolated `Zone A-Q` `0700`/`0600` `24h` TTL quarantine exclusively for *Fail-Closed Privacy Gate* blocks; `Zone B` `sanitized/` + `safe_intake_signals`; `Zone C` `events/*.jsonl`), eliminates plaintext `hash_audit_*.csv` logs, migrates Auto-FP and reconcilers to `safe_intake_signals`, and adds `socctl.py privacy` plus TUI **Zero-Standing-Raw Privacy Vault** diagnostics.

## 0.0.1 — Gemini · Antigravity Edition (Epoch 2 Foundation · Pre-release)
Unifies Runtime, Manager/TUI, `socctl.py`, and Documentation Viewer under a single **unified SemVer `0.0.1`** (`epoch: 2`, *Architected by Dimas Vidillah Christian*), establishes the modular **`soc_automation/`** package across 12 domain subpackages, eliminates 100% of duplicate Python files between `manager/` and `release/` alongside 141 obsolete files, adds `packaging/prune_dist.py`, and enables seamless cross-epoch upgrades and rollbacks (`5.33.3` ↔ `0.x.y`) without `--force`.

## 5.33.3 | Manager/TUI 1.32.3 — Gemini · Antigravity Patch
Adds **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING`)** across `feature_control.py`, TUI **1.32.3** (`[F] Feature Control Center`), and `socctl.py mode {status,idle,resume}` so workers stay online and `healthy`/`ready` for live diagnostics and hot-reload while silencing all Jira, SIEM, Telegram, `playbook_engine`, `autofp`, and `reconcile` mutations (with one-step `resume` back to the prior active profile).

## 5.33.2 | Manager/TUI 1.32.2 — Gemini · Antigravity Patch
Adds **Offline / Stopped-Safe Deploy Mode** across `deploy_manager.py`, `maintenance_readiness.py`, `socctl.py deploy` / `restart --if-running`, and TUI **1.32.2** so runtime and Manager/TUI updates apply atomically (`0600` pre-deploy backup + `py_compile` + atomic `current` switch + offline auto-rollback) when services are stopped, while preserving strict `in_flight == 0` safety and supervised graceful restarts when services are running.

## 5.33.1 | Manager/TUI 1.32.1 — Gemini · Antigravity Patch
Fixes the live Gemini readiness probe (`socctl.py gemini probe --generate`): reasoning-class models (`gemini-4-*`, `gemini-3.1-pro-preview`, `gemini-pro-latest`) now receive a sufficient `max_output_tokens` (1024; Flash 256), a 60 s timeout, and a minimal `thinking_config` when the SDK supports it, so hidden thinking tokens no longer exhaust the output budget and healthy models report `READY` instead of `EMPTY_RESPONSE`. Config-shape errors retry once without `thinking_config`; `429`/`503`/`404`/`401` are never retried. No secrets are exposed and `playbook_engine` remains opt-in `OFF`.

## 5.33.0 | Manager/TUI 1.32.0 — Gemini · Antigravity Upgrade
Adds **hidden-input `GEMINI_API_KEY` rotation** (`gemini_key_manager.py` — strict format validation, optional pre-save live verification, atomic `0600` persistence to `shared/.env` with `resolve_live_gemini_api_key()` hot-reload, and non-secret SHA-256 fingerprint auditing) and **Live Gemini Model & Quota Readiness Probe** (`READY` / `QUOTA_LIMITED` / `OVERLOADED` / `UNAVAILABLE`) across TUI **1.32.0** (`[F] Feature Control Center` & `[6] Diagnostics`) and `socctl.py gemini` CLI.

## 5.32.0 | Manager/TUI 1.31.0 — Gemini · Antigravity Upgrade
Introduces the **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) for token-saving deterministic False Positive finalization on `safe_payload` (*blockers-first*, `confidence_score >= min_confidence`, atomic `fcntl.flock` store, execution audit trail, and inactive `CANDIDATE` generation from `*_sanitized.json`), updates **`MANUAL REVIEW REQUIRED`** handling so the Jira Analysis Result custom field is never written/updated (leaving the ticket in `Waiting for User Confirmation` and sending the output-sanitized summary via Telegram only), registers the `playbook_engine` feature flag, and upgrades the TUI identity to **1.31.0 (`Gemini · Antigravity`)** with `[P] Playbook Engine Center` and `socctl.py playbook`.

## 5.31.0–5.31.6
Human Disposition Auto-Reconcile refinements, parallel worker bounds, *retry latest only* policy, string-based SIEM status handling, and observability terminal filtering.

## 5.29.0–5.30.1
SOC Learning Store phases 1 & 2 and read-only Jira changelog analyst decision synchronization.

## 5.24.5–5.24.6
Web Viewer fixes for fetch/rendering, semantic colors, cache busting, and PID/service state.

## 5.25.0
Unified Feature and AI Control Center, operating profiles, dependency resolver, audited flags, intake-only mode, and AI status panels.

## 5.25.1
AI panel markup hotfix in Web Viewer.

## 5.25.2
Worker layout improvements and collapsible health panels.

## 5.26.0
Bilingual documentation foundation.

## 5.26.1
Initial TUI reference, installation, runbook, and known-issues completeness updates.

## 5.27.0
Complete Automation Operations Manual and visual/search upgrade without altering the production pipeline.

<!-- custom-root-launcher-v1.27.9 -->
## Manager/TUI v1.27.9 — Custom Root Launcher & Installer Portability Fix

Adds a root-aware launcher, `.installation-root` metadata, shared-directory initialization, launcher validation, bilingual documentation, troubleshooting, and custom-root acceptance coverage.

<!-- cumulative-installer-generation-v1.27.10 -->
## Manager/TUI v1.27.10 - Cumulative Installer Generation Fix

Recommended for existing installations. Supports direct upgrades from v1.27.8 and v1.27.9. v1.27.9 is marked superseded.
