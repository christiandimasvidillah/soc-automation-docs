# Referensi Lengkap TUI 7-Hub (v0.6.0 · Gemini · Antigravity Edition)

## Arsitektur Modular, Header Telemetri & Entri Kompatibel

Sejak **`v0.6.0`**, antarmuka terminal dimodularisasi ke `soc_automation/tui/` (`theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) dengan `src/manager/soc_control_tui.py` sebagai entrypoint tipis kompatibel (`soc-tui`). **Persistent Telemetry Header Bar** (3 baris teratas) menampilkan versi terpadu, arsitek `Dimas Vidillah Christian`, status runtime/slot & `InFlight`, mode operasi (`FULL_AUTOMATION` / `IDLE_NON_MUTATING`), fingerprint key Gemini (`fp=...`), status kebersihan brankas `Zone A` (`0 raw (CLEAN)`), dan lencana `ERR`/`WARN`/`FAIL`.

## Susunan 7 Hub Utama (Bebas Duplikasi)

1. **`[1] Live SOC Radar & Incident Inspector`** — Dashboard, Live Ticket Processing, **Error/Warning/Failed Inspector (`[E]`)** dengan toggle **Plain-Text (`[T]`)** & **1-Click Sanitized Copy (`[C]`)**, pembuka Web Dashboard di browser host Windows (**`[W]`** → `http://127.0.0.1:8765`), Status Web Viewer, rekonsiliasi tiket hantu, dan riwayat observabilitas.
2. **`[2] Service & Operating Mode Control`** — Start All, Graceful Stop All, Restart Workers, **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` / `resume`)**, Feature & AI Dashboard, Operating Profiles, Feature Toggles, dan Start SocMaster di sesi `tmux` `soc-antigravity`.
3. **`[3] All-in-One Config & Gemini AI Center`** — Editor atomik `0600` ke `shared/.env` (Jira, SIEM, Gemini + `HASH_SECRET_KEY`, Telegram + 4 `TELEGRAM_TOPIC_*`, `RAW_QUARANTINE_TTL_HOURS`, dan Storage Lifecycle) dengan *masked input*, **Test Connection** live, Gemini Key Rotation/Probe, Preflight, Local AI, dan VirusTotal.
4. **`[4] Zero-Standing-Raw Privacy Vault`** — Status izin 3-Zona (`0700`/`0600`), penyapu yatim & TTL karantina `24 jam`, manajemen tiket terblokir `Zone A-Q` (*re-test*, *requeue*, *dismiss*, *restore*), serta uji regresi privasi.
5. **`[5] Playbook, Auto-FP & Sanitized Audit Hub`** — Sanitized Audit Viewer (`Zone B & C` saja, mendukung `[T]` plain-text), **Automated Playbook Engine (`[P]`)**, `cloud_collab_allowlist`, Controlled Auto-FP, Background Auto-FP, Human Disposition Auto-Reconcile, Completed Reanalysis, dan SOC Learning Engine.
6. **`[6] Diagnostics & Qualification Gate`** — Runtime Health Center, Operational Alert History, System/SQLite Health, Maintenance Readiness Gate, Release Qualification Gate, Secret Scan & Safe Full Installer Verification, dan Log Viewer.
7. **`[7] Release, Backup, Storage Lifecycle & Launcher`** — Deploy/Dry-run Patch & Manager Update, Rollback, Backup & Verify, **Storage Lifecycle Preview/Apply** (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7 hari, kompresi `.jsonl.gz`, dan SQLite `wal_checkpoint(TRUNCATE)` + `incremental_vacuum`), Permissions `0700`/`0600`, panduan **Windows Native Launcher (`scripts/install_windows_launcher.ps1`)**, serta tautan GitHub Pages (`[H]`).

## Pintasan & Perintah CLI `socctl.py`

```bash
python3 manager/socctl.py --root ~/SOC-Automation config status
python3 manager/socctl.py --root ~/SOC-Automation config test --target all
python3 manager/socctl.py --root ~/SOC-Automation diagnostics summary
python3 manager/socctl.py --root ~/SOC-Automation diagnostics bundle --copy
python3 manager/socctl.py --root ~/SOC-Automation lifecycle preview
python3 manager/socctl.py --root ~/SOC-Automation lifecycle apply --confirm
```
