# Referensi Lengkap TUI 7-Hub (v1.4.3 · Gemini · Antigravity Edition)

## Arsitektur Modular, Anti-Lag Split-Pane & Entri Kompatibel

Sejak **`v0.6.0`** hingga **`v1.4.3`**, antarmuka terminal dimodularisasi ke `soc_automation/tui/` (`theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) dengan `src/manager/soc_control_tui.py` sebagai entrypoint tipis kompatibel (`soc-tui`) yang dilengkapi **stdlib `.env` graceful fallback** agar tetap bisa dijalankan lewat `/usr/bin/python3` sistem tanpa `python-dotenv`. **Persistent Telemetry Header Bar** menggunakan cache TTL `7.5 detik` (refresh paksa via `[R]`) serta rendering `erase() + noutrefresh()/doupdate()` (<10 ms), menampilkan pemisahan eksplisit `TUI v1.4.3 | Runtime v...`, arsitek `Dimas Vidillah Christian`, status runtime/slot & `InFlight`, mode operasi, fingerprint key Gemini (`fp=...`), status kebersihan brankas `Zone A`, dan lencana `ERR`/`WARN`/`FAIL`. Menu utama memakai tata letak **Split-Pane dua kolom** (daftar 7-Hub di kiri, pratinjau status & sub-menu di kanan) yang otomatis nonaktif pada mode **Plain-Text (`[T]`)**, serta memiliki tombol cepat footer yang sinkron 100% (`1-7`, `E`, `C`, `W`, `P`, `F`, `T`, `R`, `H`, `0/Q`).

## Susunan 7 Hub Utama (Bebas Duplikasi)

1. **`[1] Live SOC Radar & Incident Inspector`** — Dashboard, Live Ticket Processing, **Error/Warning/Failed Inspector (`[E]`)** dengan toggle **Plain-Text (`[T]`)** & **1-Click Sanitized Copy (`[C]`)**, pembuka Web Dashboard di browser host Windows (**`[W]`** → `http://127.0.0.1:8765`), Status Web Viewer, rekonsiliasi tiket hantu, dan riwayat observabilitas.
2. **`[2] Service & Operating Mode Control`** — Start All, Graceful Stop All, Restart Workers, **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` / `resume`)**, Feature & AI Dashboard, Operating Profiles, Feature Toggles, dan Start SocMaster di sesi `tmux` `soc-antigravity`.
3. **`[3] All-in-One Config & Gemini AI Center`** — Editor atomik `0600` ke `shared/.env` (Jira, SIEM, Gemini + `HASH_SECRET_KEY`, Telegram + 4 `TELEGRAM_TOPIC_*`, `RAW_QUARANTINE_TTL_HOURS`, dan Storage Lifecycle) dengan *masked input*, **Test Connection** live, Gemini Key Rotation/Probe, Preflight, Local AI, dan VirusTotal.
4. **`[4] Zero-Standing-Raw Privacy Vault`** — Status izin 3-Zona (`0700`/`0600`), penyapu yatim & TTL karantina `24 jam`, manajemen tiket terblokir `Zone A-Q` (*re-test*, *requeue*, *dismiss*, *restore*), serta uji regresi privasi.
5. **`[5] Playbook, Auto-FP & Sanitized Audit Hub`** — Sanitized Audit Viewer (`Zone B & C` saja, mendukung `[T]` plain-text), **Automated Playbook Engine (`[P]`)**, kontrol **Autonomous Non-AI Miner & Telegram Approval (`auto-mine` / `send-pending` / `soc-playbook-miner.service`)**, `cloud_collab_allowlist`, Controlled Auto-FP, Background Auto-FP, Human Disposition Auto-Reconcile, Completed Reanalysis, dan SOC Learning Engine.
6. **`[6] Diagnostics & Qualification Gate`** — Runtime Health Center, Operational Alert History, System/SQLite Health, Maintenance Readiness Gate, Release Qualification Gate, Secret Scan & Safe Full Installer Verification, dan Log Viewer.
7. **`[7] Release, Backup, Storage Lifecycle & Launcher`** — Deploy/Dry-run Patch & Manager Update, Rollback, Backup & Verify, **Storage Lifecycle Preview/Apply** (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7 hari, kompresi `.jsonl.gz`, dan SQLite `wal_checkpoint(TRUNCATE)` + `incremental_vacuum`), Permissions `0700`/`0600`, panduan **Windows Native Launcher (`scripts/install_windows_launcher.ps1`)**, serta tautan GitHub Pages (`[H]`).

## Pintasan & Perintah CLI `socctl.py`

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

- **Unified Stack Control & Shift Auto-Start Sync (`v1.1.0`, Hub 2 & `socctl.py stack`)**: Kontrol terpadu seluruh layanan `systemd --user` (`status`, `start-all`, `stop-all`, `restart-all`, `enable-all`, `disable-all`, 1-klik **Off-Shift Shutdown**, kontrol per-layanan, serta `sync-units`), di mana `start-all` dan `restart-all` otomatis menyalakan auto-start (`ALL_ENABLED`) sedangkan `stop-all` menonaktifkannya (`ALL_DISABLED`), lengkap dengan visibilitas status `Linger` dan PID WSL2 keep-alive.
- **Targeted Assignee Takeover Allowlist (`v1.4.3`, Hub 2, `takeover_policy.py`, `socctl.py takeover` & Telegram `/takeover`)**: Submenu kustomisasi daftar *target assignee* (nama/email/`accountId`) dan *status allowlist* (default `Open`, `L1 Analysis`, `Waiting for User Confirmation`, `Waiting`) dengan pemblokiran keras terhadap status `Done` dan status disposisi, penyimpanan atomik `0600` (`shared/control/assignee_takeover_policy.json`), serta kontrol penuh langsung dari Telegram (`/takeover {status,set,on,off,clear,statuses}` dan tombol `Target Takeover`).
- **Shift Scheduler & CSV Schedule Import (`v1.4.1`, Hub 2, `shift_scheduler.py` & `socctl.py schedule import`)**: Submenu interaktif untuk memantau shift aktif/berikutnya, mengimpor file `schedule.csv` dari path Windows (`"D:\..."`) maupun WSL (`/mnt/...`) dengan validasi *fail-closed*, pilihan mode **`merge`** (gabung lintas bulan + deduplikasi kronologis) atau **`replace`**, backup otomatis `0600` di `shared/backups/`, toggle *Enable/Disable*, pemilih kebijakan *off-shift* (`HARD_STOP` ↔ `SOFT_IDLE`), *dry-run*, serta sinkronisasi `soc-shift-scheduler.timer`.
- **Assignee Takeover Toggle & Strict Guard Opsi A (`v1.1.0`–`v1.2.0`, Hub 2, `feature_control.py`, `jira_client.py`, `worker_manager.py`, `autofp_service.py`)**: Sakelar `jira_assignee_takeover` (default `OFF`) yang melindungi tiket Jira milik analis lain melalui helper terpadu `is_owned_by_other_analyst` & `is_assignee_takeover_allowed` dan guard 2 lapis (`worker_manager.py` sebelum cabang disposisi `False Incident`, `False Positive`, `Valid Threat`, `Valid Incident`, `autofp_service.poll_once()` untuk tiket `Waiting`, serta `jira_client.assign_to_me()`), tersinkronisasi langsung antara TUI serta Telegram Control Panel tanpa perlu restart layanan.
