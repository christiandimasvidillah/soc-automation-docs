# Complete 7-Hub TUI Reference (v0.6.0 · Gemini · Antigravity Edition)

## Modular Architecture, Telemetry Header & Compatible Entrypoint

Starting in **`v0.6.0`**, the terminal interface lives in `soc_automation/tui/` (`theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) with `src/manager/soc_control_tui.py` preserved as a thin compatible entrypoint (`soc-tui`). The 3-line **Persistent Telemetry Header Bar** always shows the unified version, architect `Dimas Vidillah Christian`, runtime state/slot & `InFlight` count, operating mode (`FULL_AUTOMATION` / `IDLE_NON_MUTATING`), non-secret Gemini key fingerprint (`fp=...`), `Zone A` vault hygiene (`0 raw (CLEAN)`), and live `ERR`/`WARN`/`FAIL` badges.

## The 7 Non-Overlapping Hubs

1. **`[1] Live SOC Radar & Incident Inspector`** — Dashboard, Live Ticket Processing, **Error/Warning/Failed Inspector (`[E]`)** with border-free **Plain-Text (`[T]`)** toggle & **1-Click Sanitized Copy (`[C]`)**, host browser launcher for Status Web Dashboard (**`[W]`** → `http://127.0.0.1:8765`), Status Web Viewer service controls, ghost ticket reconciliation, and observability history.
2. **`[2] Service & Operating Mode Control`** — Start All, Graceful Stop All, Restart Workers, **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` / `resume`)**, Feature & AI Dashboard, Operating Profiles, Feature Toggles, and Start SocMaster inside the `soc-antigravity` `tmux` session.
3. **`[3] All-in-One Config & Gemini AI Center`** — Atomic `0600` editor for `shared/.env` (Jira, SIEM, Gemini + `HASH_SECRET_KEY`, Telegram + 4 `TELEGRAM_TOPIC_*` routes, `RAW_QUARANTINE_TTL_HOURS`, Storage Retention) with masked input, live **Test Connection**, Gemini Key Rotation/Probe, Preflight, Local AI, and VirusTotal.
4. **`[4] Zero-Standing-Raw Privacy Vault`** — 3-Zone permission status (`0700`/`0600`), orphan crash & `24h` quarantine sweep, `Zone A-Q` reprocess/re-test/requeue/dismiss/restore controls, and privacy regression diagnostics.
5. **`[5] Playbook, Auto-FP & Sanitized Audit Hub`** — Sanitized Audit Viewer (`Zone B & C` exclusively, supports `[T]` plain-text), **Automated Playbook Engine (`[P]`)**, `cloud_collab_allowlist`, Controlled Auto-FP, Background Auto-FP, Human Disposition Auto-Reconcile, Completed Reanalysis, and SOC Learning Engine.
6. **`[6] Diagnostics & Qualification Gate`** — Runtime Health Center, Operational Alert History, System/SQLite Health, Maintenance Readiness Gate, Release Qualification Gate, Secret Scan & Safe Full Installer Verification, and Log Viewer.
7. **`[7] Release, Backup, Storage Lifecycle & Launcher`** — Patch & Manager/TUI updates, Rollback, Backup & Verification, **Storage Lifecycle Preview/Apply** (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7d, `.jsonl.gz` compression, and SQLite `wal_checkpoint(TRUNCATE)` + `incremental_vacuum`), `0700`/`0600` permission repair, **Windows Native Launcher (`scripts/install_windows_launcher.ps1`)** guide, and official GitHub Pages links (`[H]`).

## CLI `socctl.py` Extensions

```bash
python3 manager/socctl.py --root ~/SOC-Automation config status
python3 manager/socctl.py --root ~/SOC-Automation config test --target all
python3 manager/socctl.py --root ~/SOC-Automation diagnostics summary
python3 manager/socctl.py --root ~/SOC-Automation diagnostics bundle --copy
python3 manager/socctl.py --root ~/SOC-Automation lifecycle preview
python3 manager/socctl.py --root ~/SOC-Automation lifecycle apply --confirm
```
