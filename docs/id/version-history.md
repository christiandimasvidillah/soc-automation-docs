# Riwayat Versi

## 1.4.3 — Gemini · Antigravity Edition (Patch Release · Targeted Assignee Takeover Allowlist & Telegram Control)
Menambahkan kebijakan **Targeted Assignee Takeover Allowlist** (`soc_automation/takeover_policy.py`, `jira_client.py`, `worker_manager.py`, `autofp_service.py`) yang dapat dikustomisasi melalui TUI Hub `[2]`, `socctl.py takeover`, maupun Telegram (`/takeover {status,set,on,off,clear,statuses}` + tombol `Target Takeover`), membatasi pengambilan alih hanya pada *assignee* target dan status aktif yang diizinkan (`Open`, `L1 Analysis`, `Waiting for User Confirmation`, `Waiting`), serta memblokir keras status `Done` dan disposisi di Layer-1 & Layer-2.

## 1.4.2 — Gemini · Antigravity Edition (Hotfix · Shift Scheduler Auto-Start & Soft-Idle Signatures)
Memperbaiki `START_ALL_failed:TypeError` pada `soc_automation/shift_scheduler.py` (`_default_start_stack`) dengan menyesuaikan argumen pemanggilan `stack_control.start_all()` dari `sync=True` menjadi `sync_first=True, enable_autostart=True`, menyelaraskan callback `SOFT_IDLE` ke `FeatureControl.enter_idle_mode()` dan `resume_active_mode()`, serta menambahkan *contract regression test* (`tests/test_v142_shift_scheduler_stack_signature.py`).

## 1.4.1 — Gemini · Antigravity Edition (Patch Release · TUI Shift Scheduler Menu & Atomic CSV Import)
Menambahkan submenu **Shift Scheduler & CSV Schedule Import** pada TUI Hub `[2]` (`soc_automation/tui/hubs.py`) serta sub-perintah CLI `socctl.py schedule import --file <path> --mode {merge,replace} [--dry-run]`, dilengkapi normalisasi otomatis path Windows *Copy as path* (`"D:\..."` → `/mnt/d/...`), validasi ketat *fail-closed* per baris CSV sebelum menyentuh produksi, dukungan penggabungan lintas bulan tanpa duplikat (`merge`), backup otomatis `0600` di `shared/backups/`, dan penulisan atomik `0600` ke `shared/shift_schedule.csv`.

## 1.4.0 — Gemini · Antigravity Edition (Minor Release · Automated Shift Scheduler & Post-Shift Hook)
Menambahkan `soc_automation/shift_scheduler.py` (`stdlib`-only) dan sub-perintah `socctl.py schedule` berbasis CSV (`shared/shift_schedule.csv`) yang menjalankan *start-all* (`lead_in_minutes=5`) dan mode *off-shift* (`HARD_STOP` via `stop-all --disable-autostart` atau `SOFT_IDLE` via `mode idle`, `grace_drain_minutes=15`) secara *edge-triggered* (1x per shift, menghormati override manual & shift *back-to-back*), dilengkapi manajemen timer `systemd --user` (`soc-shift-scheduler.timer`), *post-shift hook* eksternal opsional (`+20m`) untuk integrasi otomasi pasca-shift terpisah, serta observabilitas *read-only* (`0-write`, patuh CSP) pada `/api/schedule`, kartu *Shift Scheduler* di Web SIEM Console, dan dasbor Telegram `soc-control-bot`.

## 1.3.0 — Gemini · Antigravity Edition (Minor Release · Unified Regression Suite, Observabilitas Karantina Gemini 404 & 3-Repo Release Orchestrator)
Menambahkan `scripts/run_regression_suite.py` (stdlib) beserta sub-perintah `socctl.py verify` dan flag opsional `socctl.py deploy --verify` untuk menyatukan uji regresi lintas-versi (`fast`/`core`/`all`), `release_qualification_gate.py`, serta pemindaian *secret* `--scan-only` dalam satu laporan JSON; menampilkan status karantina 24 jam model Gemini 404 (jumlah dan sisa TTL) secara *strictly read-only* (`0-write`, patuh CSP) pada dasbor Telegram `soc-control-bot` maupun kartu *Google Gemini* di tab *Health* Web SIEM Console (`127.0.0.1:8765`); serta menghadirkan `scripts/release_orchestrator.py` untuk mengotomatiskan build dan pemindaian 3 arsip rilis, pemulihan arsip patch dari `updates/applied/` berverifikasi `SHA256SUMS`, dan audit sinkronisasi wajib 3 repositori GitHub.

## 1.2.0 — Gemini · Antigravity Edition (Minor Release · Auto-Quarantine Model Gemini 404 24 Jam & Unified Strict Assignee Guard Opsi A)
Menambahkan auto-quarantine persisten 24 jam (`86400` detik) untuk model Gemini yang mengembalikan error `404` / `NOT_FOUND` pada `gemini_manager.py` (disimpan atomik `0600` di `<SOC_ROOT>/shared/gemini_model_quarantine.json`, otomatis kedaluwarsa saat `time.time() >= expires_at`, dilewati pada `_discover_models()` serta `_ordered_usable_models()`, diekspos oleh `get_rotation_snapshot()` dan `ai_health.snapshot(..., read_only=True)` dengan `0` disk write, serta mengirim 1x operational alert tersanitasi `GEMINI_MODEL_QUARANTINED_404` melalui `OperationalAlertManager` dengan field `model` & `quarantine_hours=24`); serta menyatukan strict assignee guard Opsi A lintas seluruh jalur (`jira_client.py` `is_owned_by_other_analyst` & `is_assignee_takeover_allowed`, dipindahkan di atas cabang `disposition_statuses` pada `worker_manager.py` untuk melindungi status Open, L1 Analysis, Waiting, `False Incident`, `False Positive`, `Valid Threat`, dan `Valid Incident`, serta diterapkan pada `autofp_service.poll_once()` dengan `fields=['key', 'status', 'assignee']` agar tiket milik analis lain di-skip ketika `jira_assignee_takeover=OFF`).

## 1.1.0 — Gemini · Antigravity Edition (Minor Release · Assignee Takeover Toggle, Unified Shift Auto-Start & Telegram Control Panel v3.3)
Menambahkan sakelar fitur `jira_assignee_takeover` (default `OFF`) pada `feature_control.py` dengan perlindungan 2 lapis (`worker_manager.py` & `jira_client.py`) anti *race condition* agar tiket Jira yang sudah ditangani analis lain otomatis di-*skip* kecuali diaktifkan eksplisit lewat TUI Hub 2 atau Telegram Control Panel tanpa perlu restart layanan; menyelaraskan `Start All` dan `Restart All` di TUI, CLI `socctl`, serta bot Telegram agar otomatis mengaktifkan `systemd --user enable` (`ALL_ENABLED`) dan `Stop All` menonaktifkan auto-start (`ALL_DISABLED`) untuk mode Off-Shift; mengonsolidasikan `scripts/soc_control_bot.py` ke repositori utama dengan tata letak tombol `4 × 2` ramah layar ponsel, toggle langsung `Takeover: ON/OFF`, eksekusi langsung ke `socctl.py stack`, redaksi log *secret* `httpx`, dan Watchdog berbasis status `systemd` (hening saat `OFF_SHIFT`, peringatan tunggal hanya saat *crash* atau OOM); serta menghapus model nonaktif `gemini-4-argon` (`404 NOT_FOUND`) dari rotasi fallback sehingga seluruh 18 model cadangan tetap `AVAILABLE`.

## 1.0.9 — Gemini · Antigravity Edition (GA Patch · Stack Health Watchdog, Telemetri Stack Read-Only & Polesan TUI)
Memperbaiki tumpang-tindih baris 2 pada viewer TUI (`app.py`), menampilkan telemetri **Unified Stack Control** secara *strictly read-only* (`/api/stack` dan `/api/services`) sebagai kartu ringkasan patuh CSP di tab Health Web SIEM Console (`127.0.0.1:8765`), menambahkan **Stack Health Watchdog** sadar Off-Shift (`soc_automation/stack_watchdog.py`, `socctl.py stack watchdog`, dan TUI Hub 2) dengan notifikasi tersanitasi ke `TELEGRAM_TOPIC_OPS_HEALTH` saat unit inti mati atau mengalami *restart loop* (`NRestarts`), menyediakan `scripts/run_regression_suite.py` (stdlib) dan `scripts/release_orchestrator.py`, serta menyempurnakan `build_full_local_installer.py --output` agar menerima path file `.zip` maupun direktori.

## 1.0.8 — Gemini · Antigravity Edition (GA Patch · Unified Stack Control & Hardened WSL2 Keep-Alive)
Menambahkan **Unified Stack Control** (`soc_automation/stack_control.py`, `socctl.py stack {status,start-all,stop-all,restart-all,enable-all,disable-all,sync-units,service}`, dan submenu Hub 2 TUI) sebagai pusat kendali tunggal seluruh layanan `systemd --user` (`soc-master`, `soc-viewer`, `soc-playbook-miner`, `soc-human-disposition-reconcile`, serta pemantauan unit opsional/legacy), mencakup 1-klik **Off-Shift Shutdown (Graceful Stop ALL + Disable Auto-Start)**, kontrol per-layanan, dan visibilitas `Linger` + PID WSL2 keep-alive; memperbarui `start_all_services.py`, `graceful_stop_all.py`, `socctl.py dashboard stop`, dan `service_status.py` ke dukungan `systemd --user` native; serta menyempurnakan `install_windows_launcher.ps1` dengan `--exec /usr/bin/sleep infinity`, *auto-fallback* distro default, diagnostik `tray.log`, dan menu Off-Shift di *system tray*.

## 1.0.7 — Gemini · Antigravity Edition (GA Patch · Windows Native System Tray & WSL2 Keep-Alive)
Menambahkan Windows Native System Tray Controller (`soc-tray.ps1` + `wscript.exe` melalui `install_windows_launcher.ps1`) dengan penahan sesi WSL2 keep-alive agar menutup jendela terminal `soc-tui` tidak memicu *auto-shutdown* WSL2, lengkap dengan menu klik kanan Open TUI, Open Web SIEM Console, Start Automation Stack, Check Live Status, dan Graceful Stop ALL.

## 1.0.6 — Gemini · Antigravity Edition (GA Patch · Optimasi Latensi 7-Hub TUI)
Mengoptimalkan responsivitas 7-Hub TUI melalui pembaruan header non-blocking, *backward-seek log inspector*, dan pemuatan *live queue* inkremental.

## 1.0.5 — Gemini · Antigravity Edition (GA Patch · Jira FP Backfill & 12-Rule Host-Agnostic Safe Playbook Mining)
Menambahkan pipeline **Jira False Positive & Zero-Standing-Raw SIEM Link Backfill** (`jira_fp_backfill.py`, batch `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, default 100% Non-AI `PLAYBOOK_MINER_AI_ASSIST=false`) yang menyinkronkan tiket FP Jira terkonfirmasi, mensanitasi JSON SIEM melalui `PrivacyManager.prepare_payload(..., persist_zone_b=True)` dengan lease Zone A `0` detik, menyimpan label tersanitasi di tabel `jira_fp_backfill` pada `shared/playbook_approval.sqlite3` (`0600`), serta menghubungkannya ke `load_comprehensive_dispositions()` dan `approval-status` (`backfill_count`); menambahkan dukungan `allow_system_signed` ber-kunci vendor + executable non-user-writable pada `playbook_engine.py` & `auto_miner.py`, penguncian ganda single-user + single-host `twg-upkeep.vbs`, normalisasi lintas-host (`discover_candidates_from_corpus()`), serta sub-perintah `socctl.py playbook {backfill-jira,seed-v105}` dan penyelarasan versi terpadu **`1.0.5`** di Runtime, Manager/TUI, dan Web SIEM Console (`127.0.0.1:8765`, *strictly read-only*).

## 1.0.4 — Gemini · Antigravity Edition (GA Patch · Autonomous Non-AI Playbook Miner & Telegram Approval)
Menambahkan layanan terjadwal `soc-playbook-miner.service` (interval default `30 menit`, `PLAYBOOK_MINER_MIN_FP=10`, ber-`flock` poller tunggal `shared/control/telegram_getupdates.lock`) untuk menambang kandidat playbook 100% Non-AI secara deterministik dari Zone B `*_sanitized.json` dengan gerbang adversarial 5-lapisan `0`-TP dan penyimpanan `shared/playbook_approval.sqlite3` (`0600`); menambahkan alur persetujuan interaktif 100% via Telegram (`Aktifkan`, `Ulas Lagi`, `Tolak`) ke `TELEGRAM_TOPIC_AUTO_CLOSE` (atau override `TELEGRAM_TOPIC_PLAYBOOK_APPROVAL`) disertai daftar pengesah wajib *fail-closed* `TELEGRAM_APPROVER_USER_IDS`, anti-replay SHA-256, pemeriksaan webhook, *backoff* `HTTP 409`, serta *hot-reload* `.env`; menonaktifkan (`DISABLED`) `pb-mined-edc5788f2b` disertai backup `0600`, mengantrekan 5 kandidat awal terverifikasi ke `PENDING_APPROVAL`, dan menyelaraskan versi terpadu **`1.0.4`** pada Runtime, `socctl.py`, `soc_control_tui.py`, dan Web SIEM Console (`127.0.0.1:8765`, *strictly read-only*).

## 1.0.3 — Gemini · Antigravity Edition (GA Patch · Live Queue Hygiene & Reconciler Telemetry Fix)
Membersihkan antrean **Live Ticket Processing** pada Web SIEM Console (`soc_viewer.py`) dengan penyaringan stage/status terminal serta *dead-PID guard* secara *strictly read-only* (`0-write`) dan menyelaraskan `active_in_flight`, memperbaiki *forwarding* argumen `emit_ticket_event()` pada `human_analysis_reconciler.py` agar rekonsiliasi `COMPLETED` menimpa *live state* lama, memisahkan eviksi *live state* dari retensi audit `FAILED` 30 hari di `runtime_events.py` dan `ticket_history_retention.py`, serta memindahkan atribut `style=` inline pada `viewer_static/index.html` ke `viewer_static/app.css` demi kepatuhan CSP penuh.

## 1.0.2 — Gemini · Antigravity Edition (GA Patch · Model Telemetry & Web Analytics)
Memperluas rotasi fallback Gemini bawaan menjadi 19 model teks aktif dengan pelacakan model per-thread (`threading.local()`), menampilkan nama model Gemini aktif pada notifikasi Telegram (`AI Analysis (Gemini) · <model>`), menambahkan endpoint `/api/ai-models` beserta panel *dropdown* dan grafik SVG output per model pada Web SIEM Console, serta memperbaiki deteksi `ERROR` palsu pada kategori sanitasi `EXCEPTION_ID`/`EXCEPTION_LIST_ID` di `inspector.py`.

## 1.0.1 — Gemini · Antigravity Edition (GA Patch · Privacy Hardening & Jira/Telegram Formatting)
Memperkuat sanitasi privasi argumen password posisional pada perintah `net user` (`process.command_line` dan `process.args`) dengan tetap mempertahankan pemeriksaan PAM *read-only* dan flag `/domain`, membersihkan format field `Analysis Result` Jira pada penutupan Playbook dan Shared Allowlist agar hanya memuat alasan teknis bersih tanpa ID/reason code internal, menambahkan header serta baris `Source` eksplisit pada notifikasi Telegram (`AI Analysis (Gemini)`, `Playbook (Non-AI)`, `Shared Allowlist (Non-AI)`), serta menyelaraskan versi terpadu `1.0.1` (`epoch: 2`) pada runtime, `socctl.py`, dan Web SIEM Console.

## 1.0.0 — Gemini · Antigravity Edition (General Availability · Epoch 2 Unified Release)
Merampungkan rilis **General Availability (`v1.0.0`, `epoch: 2`)** dengan membalik prioritas resolusi `viewer_static` di `soc_viewer.py` agar selalu memprioritaskan `Path(__file__).resolve().parent / "viewer_static"` sebelum *fallback* ke `SOC_ROOT/current/viewer_static`, menyeragamkan label kaki sidebar konsol Web SIEM menjadi **`Console v1.0.0 | Runtime ...`** (berikut field `console_version` pada `/api/overview`), menambahkan test integrasi *sandbox* otomatis (`test_v100_ga_clean_install_and_upgrade.py` untuk *clean-install*, upgrade lintas-*epoch* `v5.33.3` -> `v1.0.0`, izin `.env` `0600`, eksekusi `/usr/bin/python3` tanpa virtualenv, dan 0 *disk-write* seluruh endpoint `GET`), serta menerbitkan catatan rilis arsitektur lengkap `v0.0.1` -> `v1.0.0` GA dan panduan upgrade `v5.33.3` -> `v1.0.0`.

## 0.9.0 — Gemini · Antigravity Edition (Ground-Up SIEM Console, Pure Read-Only Viewer & Test Suite Modernization · Pre-release)
Memperbaiki bug penulisan disk pada viewer dengan mode **`read_only=True`** penuh (`FeatureControl`, `ai_health`, `soc_status`, `service_status`, `PlaybookStore`, `StagingVault`, dan fallback SQLite `immutable=1`) sehingga 100% endpoint `GET` (`/` & `/api/*`) menulis **0 byte / 0 file `.tmp`** ke `SOC_ROOT`, sekaligus menangani `BrokenPipeError`/`ConnectionResetError` secara senyap; membangun ulang total **SIEM Security Operations Console (`127.0.0.1:8765`)** bergaya Wazuh/Elastic (*full-viewport obsidian shell* `100vw x 100vh`, *Collapsible Left Navigation Rail* 6 view terpisah, *Global Top Query & Time Bar* `15m`–`All` + *Auto-Refresh*, 4+ grafik SVG 12-kolom, tabel ber-pagination `15/25/50` + sorting, dan *Right Flyout Inspector* `[Table View]` & `[Sanitized JSON]`); serta memodernisasi seluruh test warisan agar kompatibel dengan kontrak *Epoch 2* hingga 100% suite lolos disertai *soak gate* `v0.9.0`.

## 0.8.0 — Gemini · Antigravity Edition (SIEM Web Dashboard, Playbook 100% Non-AI & TUI Anti-Lag · Pre-release)
Mengoptimalkan performa TUI (`7.5s` TTL cache pada `TelemetryHeader` & inspektor, refresh paksa `[R]`, rendering bebas kedip `erase() + noutrefresh()/doupdate()`, Split-Pane menu utama dua kolom yang otomatis nonaktif di mode Plain-Text `[T]`, pemisahan eksplisit `TUI v0.8.0 | Runtime v...` di header, quick keys sinkron 100%, serta stdlib `.env` fallback di `config.py` tanpa `python-dotenv`); membangun **SIEM Web Dashboard lokal** bertema gelap (`127.0.0.1:8765` *strict loopback* & *read-only*, KPI + grafik SVG, status Zone A/A-Q/B Vault, insiden tersanitasi, panel error/warning, kontrol `socctl.py dashboard` & TUI `[W]`); menambahkan **Playbook Engine 100% Non-AI (`pattern_miner.py`)** untuk *deterministic pattern mining* dan rekomendasi penanganan tanpa panggilan LLM dengan seluruh safety gate *fail-closed* tetap terjaga; serta memverifikasi routing **Telegram 4-Topics** (*Triage*, *Auto-Close*, *Privacy/Errors*, *Ops/Health*) secara *end-to-end* beserta sanitasi teks dan fallback aman saat ID topik kosong.

## 0.6.0 — Gemini · Antigravity Edition (Modular 7-Hub TUI, All-in-One Config Center & Windows Native Launcher · Pre-release)
Memecah `soc_control_tui.py` monolitik menjadi paket modular 7-Hub (`soc_automation/tui/`: `theme.py`, `header_bar.py`, `config_center.py`, `inspector.py`, `storage_lifecycle.py`, `hubs.py`, `app.py`) dilengkapi **Persistent Telemetry Header Bar** dan thin entrypoint kompatibel; menambahkan **All-in-One `.env` Safe Config Center (`0600`)** beserta dukungan 4 saluran topik Telegram (`TELEGRAM_TOPIC_*`), pengaturan `RAW_QUARANTINE_TTL_HOURS`, dan **Test Connection** live; menambahkan **Error/Warning/Failed Inspector** dengan toggle **[T] Plain-Text Mode** dan tombol **[C] 1-Click Sanitized Troubleshooting Copy** (`clip.exe` + fallback `0600`); menerapkan pemangkasan **Storage Lifecycle** (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7 hari, rotasi `.jsonl.gz` `0600`, dan SQLite `incremental_vacuum`); serta menyediakan generator shortcut Windows **Native Launcher** (`scripts/install_windows_launcher.ps1`) dan pintasan **`[W]`** untuk membuka `http://127.0.0.1:8765` di browser Windows.

## 0.4.0 — Gemini · Antigravity Edition (Brand Scrub, Docs Viewer Removal & Public Hygiene Gate · Pre-release)
Memensiunkan permanen layanan lokal **Runtime Documentation Viewer** (`soc_docs_server.py`, `docs_static/`, port `8766`, dan flag `documentation_viewer` dengan migrasi otomatis pada `feature_flags.json`) serta mengalihkan akses dokumentasi TUI (`[7]`/`[H]`) dan `socctl.py docs` ke portal resmi GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`); menghapus seluruh residu tipografi vendor warisan dan fallback domain/proyek/SIEM organisasi ter-hardcode (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, dan `SIEM_API_BASE_URL` wajib *fail-closed* dari `shared/.env`); mengganti seluruh fixture domain penyewa awan warisan pada pengujian dengan domain sintetis RFC 2606 (`corp.example.invalid`); mengalihkan sesi `tmux` default ke **`soc-antigravity`** (dengan transisi otomatis sesi warisan `soc-bot`); serta memodularisasi kebijakan kolaborasi awan ke **`cloud_collab_allowlist`** (*Google Workspace Drive* & *SharePoint/OneDrive*).

## 0.2.0 — Gemini · Antigravity Edition (Zero-Standing-Raw Security Vault · Pre-release)
Menerapkan **isolasi brankas keamanan 3-zona** (`Zone A` `shared/staging/raw_siem/` berizin `0700`/`0600` `O_EXCL|O_NOFOLLOW` dengan penghapusan `0` detik di `try/finally` + *startup/periodic orphan crash sweep* setiap `300s`; karantina terisolasi `Zone A-Q` `0700`/`0600` ber-TTL `24 jam` khusus tiket terblokir *Fail-Closed Privacy Gate*; `Zone B` `sanitized/` + `safe_intake_signals`; `Zone C` `events/*.jsonl`), menghapus permanen penulisan `hash_audit_*.csv` *plaintext*, memigrasikan Auto-FP dan rekonsiliasi ke `safe_intake_signals`, serta menambahkan `socctl.py privacy` dan diagnostik TUI **Zero-Standing-Raw Privacy Vault**.

## 0.0.1 — Gemini · Antigravity Edition (Epoch 2 Foundation · Pre-release)
Menyatukan nomor versi Runtime, Manager/TUI, `socctl.py`, dan Documentation Viewer ke **SemVer terpadu `0.0.1`** (`epoch: 2`, *Architected by Dimas Vidillah Christian*), membangun struktur paket modular **`soc_automation/`** (12 subpaket domain), menghapus 100% duplikasi kode antara `manager/` dan `release/` serta 141 file sampah/warisan, menambahkan `packaging/prune_dist.py`, dan menghadirkan transisi *upgrade/rollback* lintas-*epoch* (`5.33.3` ↔ `0.x.y`) tanpa `--force`.

## 5.33.3 | Manager/TUI 1.32.3 — Gemini · Antigravity Patch
Menambahkan **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING`)** pada `feature_control.py`, TUI **1.32.3** (`[F] Feature Control Center`), dan `socctl.py mode {status,idle,resume}` agar layanan/worker tetap menyala dan `healthy`/`ready` untuk diagnostik live & hot-reload, sembari menonaktifkan/membungkam seluruh mutasi terhadap tiket Jira, alert SIEM, notifikasi Telegram, `playbook_engine`, `autofp`, dan `reconcile` (dengan fitur `resume` satu langkah ke profil aktif sebelumnya).

## 5.33.2 | Manager/TUI 1.32.2 — Gemini · Antigravity Patch
Menambahkan **Offline / Stopped-Safe Deploy Mode** pada `deploy_manager.py`, `maintenance_readiness.py`, `socctl.py deploy` / `restart --if-running`, dan TUI **1.32.2** agar pembaruan paket runtime maupun Manager/TUI tetap berjalan secara transaksional (backup `0600` + `py_compile` + peralihan atomik `current` + rollback offline otomatis) saat layanan sedang berhenti (*stopped*), sambil tetap menjaga proteksi ketat `in_flight == 0` dan graceful restart saat layanan sedang menyala (*online*).

## 5.33.1 | Manager/TUI 1.32.1 — Gemini · Antigravity Patch
Memperbaiki live probe kesiapan Gemini (`socctl.py gemini probe --generate`): model kelas reasoning (`gemini-4-*`, `gemini-3.1-pro-preview`, `gemini-pro-latest`) kini mendapat `max_output_tokens` memadai (1024; Flash 256), timeout 60 detik, dan `thinking_config` minimal bila SDK mendukung, sehingga thinking token tersembunyi tidak lagi menghabiskan jatah output dan model sehat terbaca `READY`, bukan `EMPTY_RESPONSE`. Error bentuk konfigurasi diulang sekali tanpa `thinking_config`; `429`/`503`/`404`/`401` tidak pernah diulang. Tidak ada rahasia terekspos dan `playbook_engine` tetap opt-in `OFF`.

## 5.33.0 | Manager/TUI 1.32.0 — Gemini · Antigravity Upgrade
Menambahkan manajemen rotasi **`GEMINI_API_KEY` berbasis input tersembunyi** (`gemini_key_manager.py` — validasi format ketat, verifikasi pra-simpan opsional, penyimpanan atomik `0600` ke `shared/.env` dengan hot-reload `resolve_live_gemini_api_key()`, serta audit fingerprint SHA-256 non-rahasia) dan **Live Gemini Model & Quota Readiness Probe** (`READY` / `QUOTA_LIMITED` / `OVERLOADED` / `UNAVAILABLE`) pada TUI **1.32.0** (`[F] Feature Control Center` & `[6] Diagnostics`) serta CLI `socctl.py gemini`.

## 5.32.0 | Manager/TUI 1.31.0 — Gemini · Antigravity Upgrade
Menambahkan **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) untuk evaluasi False Positive deterministik hemat token di atas `safe_payload` (*blockers-first*, `confidence_score >= min_confidence`, atomic `fcntl.flock` store, audit eksekusi, dan generator kandidat `CANDIDATE` dari `*_sanitized.json`), memperbarui perilaku **`MANUAL REVIEW REQUIRED`** agar melewati penulisan custom field Analysis Result di Jira (tiket tetap di `Waiting for User Confirmation` dan notifikasi tersanitasi dikirim ke Telegram saja), mendaftarkan flag `playbook_engine`, serta menaikkan identitas TUI ke **1.31.0 (`Gemini · Antigravity`)** lengkap dengan `[P] Playbook Engine Center` dan `socctl.py playbook`.

## 5.31.0–5.31.6
Penyempurnaan Human Disposition Auto-Reconcile, batas worker paralel, kebijakan *retry latest only*, penanganan status SIEM berbasis string, dan filter terminal observabilitas.

## 5.29.0–5.30.1
SOC Learning Store fase 1 & 2 serta sinkronisasi read-only keputusan analis dari changelog Jira.

## 5.24.5–5.24.6
Perbaikan Web Viewer: fetch helper/rendering, semantic colors, cache busting, PID/service state.

## 5.25.0
Unified Feature & AI Control Center, profile, dependency resolver, audited flags, intake-only, model/status AI.

## 5.25.1
Hotfix markup panel AI pada Web Viewer.

## 5.25.2
Workers dipindahkan ke atas; Feature & AI Health dan Service Health menjadi dropdown.

## 5.26.0
Fondasi dokumentasi bilingual.

## 5.26.1
Koreksi kelengkapan awal: referensi menu TUI, instalasi, runbook, known issues.

## 5.27.0
Complete Automation Operations Manual: instalasi keseluruhan automation, konfigurasi, semua control surface, pipeline, security, testing, troubleshooting, runbook, migration/rollback, serta visual dan search upgrade. Tidak mengubah pipeline produksi.

<!-- custom-root-launcher-v1.27.9 -->
## Manager/TUI v1.27.9 — Custom Root Launcher & Installer Portability Fix

Menambahkan launcher root-aware, metadata `.installation-root`, shared directory initialization, validasi launcher, dokumentasi bilingual, troubleshooting, dan acceptance custom root.

<!-- cumulative-installer-generation-v1.27.10 -->
## Manager/TUI v1.27.10 - Cumulative Installer Generation Fix

Direkomendasikan untuk instalasi existing. Mendukung upgrade langsung dari v1.27.8 dan v1.27.9. v1.27.9 ditandai superseded.
