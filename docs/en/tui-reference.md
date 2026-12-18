# Complete 7-Hub TUI Reference (v1.4.3 · Gemini · Antigravity Edition)

## Modular Architecture, Anti-Lag Split-Pane & Compatible Entrypoint

Introduced in **`v0.6.0`** and finalized through **`v1.4.3`**, the terminal interface lives in `soc_automation/tui/` (`theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) with `src/manager/soc_control_tui.py` preserved as a thin compatible entrypoint (`soc-tui`) featuring a **stdlib `.env` graceful fallback** so it runs cleanly under system `/usr/bin/python3` even without `python-dotenv`. The **Persistent Telemetry Header Bar** uses a `7.5s` TTL cache (force-refreshed via `[R]`) and `erase() + noutrefresh()/doupdate()` (<10 ms keypress latency), explicitly displaying `TUI v1.4.3 | Runtime v...`, architect `Dimas Vidillah Christian`, runtime state/slot & `InFlight`, operating mode, non-secret Gemini key fingerprint (`fp=...`), `Zone A` vault hygiene, and live `ERR`/`WARN`/`FAIL` badges. The Main Menu presents a two-column **Split-Pane layout** (7-Hub list on the left, cached Hub status & sub-menu preview on the right) that automatically disables in **Plain-Text (`[T]`)** mode, with 100% synced quick keys (`1-7`, `E`, `C`, `W`, `P`, `F`, `T`, `R`, `H`, `0/Q`).

## The 7 Non-Overlapping Hubs

1. **`[1] Live SOC Radar & Incident Inspector`** — Dashboard, Live Ticket Processing, **Error/Warning/Failed Inspector (`[E]`)** with border-free **Plain-Text (`[T]`)** toggle & **1-Click Sanitized Copy (`[C]`)**, host browser launcher for Status Web Dashboard (**`[W]`** → `http://127.0.0.1:8765`), Status Web Viewer service controls, ghost ticket reconciliation, and observability history.
2. **`[2] Service & Operating Mode Control`** — Start All, Graceful Stop All, Restart Workers, **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` / `resume`)**, Feature & AI Dashboard, Operating Profiles, Feature Toggles, and Start SocMaster inside the `soc-antigravity` `tmux` session.
3. **`[3] All-in-One Config & Gemini AI Center`** — Atomic `0600` editor for `shared/.env` (Jira, SIEM, Gemini + `HASH_SECRET_KEY`, Telegram + 4 `TELEGRAM_TOPIC_*` routes, `RAW_QUARANTINE_TTL_HOURS`, Storage Retention) with masked input, live **Test Connection**, Gemini Key Rotation/Probe, Preflight, Local AI, and VirusTotal.
4. **`[4] Zero-Standing-Raw Privacy Vault`** — 3-Zone permission status (`0700`/`0600`), orphan crash & `24h` quarantine sweep, `Zone A-Q` reprocess/re-test/requeue/dismiss/restore controls, and privacy regression diagnostics.
5. **`[5] Playbook, Auto-FP & Sanitized Audit Hub`** — Sanitized Audit Viewer (`Zone B & C` exclusively, supports `[T]` plain-text), **Automated Playbook Engine (`[P]`)**, **Autonomous Non-AI Miner & Telegram Approval (`auto-mine` / `send-pending` / `soc-playbook-miner.service`)**, `cloud_collab_allowlist`, Controlled Auto-FP, Background Auto-FP, Human Disposition Auto-Reconcile, Completed Reanalysis, and SOC Learning Engine.
6. **`[6] Diagnostics & Qualification Gate`** — Runtime Health Center, Operational Alert History, System/SQLite Health, Maintenance Readiness Gate, Release Qualification Gate, Secret Scan & Safe Full Installer Verification, and Log Viewer.
7. **`[7] Release, Backup, Storage Lifecycle & Launcher`** — Patch & Manager/TUI updates, Rollback, Backup & Verification, **Storage Lifecycle Preview/Apply** (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7d, `.jsonl.gz` compression, and SQLite `wal_checkpoint(TRUNCATE)` + `incremental_vacuum`), `0700`/`0600` permission repair, **Windows Native Launcher (`scripts/install_windows_launcher.ps1`)** guide, and official GitHub Pages links (`[H]`).

## CLI `socctl.py` Extensions

```bash
python3 manager/socctl.py --root ~/SOC-Automation config status
python3 manager/socctl.py --root ~/SOC-Automation config test --target all
python3 manager/socctl.py --root ~/SOC-Automation dashboard start
python3 manager/socctl.py --root ~/SOC-Automation dashboard status
python3 manager/socctl.py --root ~/SOC-Automation dashboard stop
python3 manager/socctl.py --root ~/SOC-Automation playbook mine-patterns --source-dir ~/SOC-Automation/shared/audit_logs/sanitized --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook recommend --synthetic
python3 manager/socctl.py --root ~/SOC-Automation playbook auto-mine --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook backfill-jira --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook seed-v105 --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook approval-status
python3 manager/socctl.py --root ~/SOC-Automation playbook send-pending
python3 manager/socctl.py --root ~/SOC-Automation playbook unsuppress <playbook-id-or-fingerprint>
python3 manager/socctl.py --root ~/SOC-Automation config set TELEGRAM_APPROVER_USER_IDS --value "<USER_ID>"
python3 manager/socctl.py --root ~/SOC-Automation diagnostics summary
python3 manager/socctl.py --root ~/SOC-Automation diagnostics bundle --copy
python3 manager/socctl.py --root ~/SOC-Automation lifecycle preview
python3 manager/socctl.py --root ~/SOC-Automation lifecycle apply --confirm
```

- **Unified Stack Control & Shift Auto-Start Sync (`v1.1.0`, Hub 2 & `socctl.py stack`)**: Single-pane `systemd --user` lifecycle management (`status`, `start-all`, `stop-all`, `restart-all`, `enable-all`, `disable-all`, 1-click **Off-Shift Shutdown**, individual service control, and `sync-units`), where `start-all` and `restart-all` automatically enable auto-start (`ALL_ENABLED`) while `stop-all` disables auto-start (`ALL_DISABLED`), alongside live `Linger` and WSL2 keep-alive PID visibility.
- **Targeted Assignee Takeover Allowlist (`v1.4.3`, Hub 2, `takeover_policy.py`, `socctl.py takeover` & Telegram `/takeover`)**: Submenu to configure custom target assignees (name/email/`accountId`) and allowed workflow statuses (default `Open`, `L1 Analysis`, `Waiting for User Confirmation`, `Waiting`) with hard blocks on `Done` and disposition statuses, atomic `0600` persistence (`shared/control/assignee_takeover_policy.json`), and full Telegram control (`/takeover {status,set,on,off,clear,statuses}` plus the `Target Takeover` inline button).
- **Shift Scheduler & CSV Schedule Import (`v1.4.1`, Hub 2, `shift_scheduler.py` & `socctl.py schedule import`)**: Interactive submenu to inspect active/next shifts, import `schedule.csv` from Windows (`"D:\..."`) or WSL (`/mnt/...`) paths with fail-closed validation, choose chronological deduplicated **`merge`** (for monthly rollovers) or **`replace`** modes with automatic `0600` backups in `shared/backups/`, toggle scheduler ON/OFF, switch `HARD_STOP` ↔ `SOFT_IDLE` off-shift policies, run dry-run previews, and sync `soc-shift-scheduler.timer`.
- **Assignee Takeover Toggle & Option A Strict Guard (`v1.1.0`–`v1.2.0`, Hub 2, `feature_control.py`, `jira_client.py`, `worker_manager.py`, `autofp_service.py`)**: Live `jira_assignee_takeover` switch (default `OFF`) enforced via unified helpers `is_owned_by_other_analyst` & `is_assignee_takeover_allowed` across Intake, Disposition (`False Incident`, `False Positive`, `Valid Threat`, `Valid Incident`), `autofp_service.poll_once()` (`Waiting` tickets), and `jira_client.assign_to_me()`, skipping analyst-owned tickets unless explicitly enabled from TUI or Telegram Control Panel without restarting services.
