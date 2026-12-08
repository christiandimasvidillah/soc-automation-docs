# Konfigurasi

## `.env` Wajib (*Fail-Closed*) & Hot-Reload Otoritatif

Kelompok konfigurasi mencakup `JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_ACCOUNT_ID`, `SIEM_API_BASE_URL`, `ELASTIC_API_KEY`, `GEMINI_API_KEY`, `HASH_SECRET_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, Local AI provider/model/endpoint, polling interval, worker count, timeout, dan policy feature. Mulai **`v0.4.0`**, seluruh domain organisasi dan proyek (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, dan `SIEM_API_BASE_URL`) bersifat **wajib (`get_required_env`) tanpa fallback ter-hardcode**, sehingga kode sumber bebas dari identitas organisasi internal. Nilai secret tidak pernah ditampilkan di dashboard; cukup `CONFIGURED` atau `MISSING`.

File `shared/.env` dimuat secara **otoritatif** (`override=True`) di atas environment proses warisan (`shell`, `tmux`, maupun `systemd --user`), serta dipantau secara dinamis (`resolve_live_gemini_api_key()`) sehingga pembaruan `GEMINI_API_KEY` langsung diterapkan ulang pada client Gemini dan mereset cache rotasi model tanpa risiko *stale credential*. Mulai **`v0.8.0`**, `config.py` juga menyediakan **stdlib `.env` graceful fallback** agar TUI tetap dapat diluncurkan dengan `/usr/bin/python3` sistem tanpa `python-dotenv`.

## All-in-One Configuration Center (`.env` Safe Editor `0600` — v0.8.0)

Melalui **Hub `[3] All-in-One Config & Gemini AI Center`** di TUI atau `socctl.py config {status,set,test}`, operator dapat mengelola seluruh variabel secara aman tanpa membuka `shared/.env`:

- **Cakupan Variabel**: Jira (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, kredensial), Elastic SIEM (`SIEM_API_BASE_URL`, `ELASTIC_API_KEY`), Gemini (`GEMINI_API_KEY`) & `HASH_SECRET_KEY`, Telegram (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, routing topik `TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, `TELEGRAM_TOPIC_OPS_HEALTH`, `TELEGRAM_TOPIC_PLAYBOOK_APPROVAL`, serta pengesah playbook wajib `TELEGRAM_APPROVER_USER_IDS` yang di-*hot-reload* dinamis), konfigurasi *Autonomous Playbook Miner* & Jira FP Backfill (`PLAYBOOK_MINER_INTERVAL_SECONDS=1800`, `PLAYBOOK_MINER_MIN_FP=10`, `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, `PLAYBOOK_MINER_JIRA_JQL`, `PLAYBOOK_MINER_AI_ASSIST=false`), `RAW_QUARANTINE_TTL_HOURS` (`0`–`24`), dan parameter Storage Lifecycle (`MAX_BACKUP_ARCHIVES`, `BACKUP_BEFORE_RETENTION_DAYS`, `JSONL_ROTATE_MAX_MB`, `JSONL_RETENTION_DAYS`).
- **Masked Input & Penulisan Atomik**: seluruh field rahasia memakai input bermasking (`getpass`/`--stdin`) dan tidak pernah mencetak nilai plaintext maupun awalan karakter di TUI/CLI; hanya fingerprint 12-hex SHA-256 (`fp=...`) yang dicatat. Penulisan menggunakan `O_CREAT | O_EXCL | O_WRONLY | O_NOFOLLOW` + `chmod 0600` + `fcntl.flock` + `fsync`, dilengkapi fitur **Test Connection** live.

## Rotasi `GEMINI_API_KEY` Aman (Hidden Input & Atomic `0600`)

Pembaruan `GEMINI_API_KEY` dilakukan tanpa pernah membuka atau menampilkan isi `shared/.env` di layar maupun histori shell:

- **TUI**: buka **`[F] Feature Control Center`** atau **`[6] Diagnostics` → `Gemini API & Model Center` → `Update/rotate GEMINI_API_KEY (hidden input)`**. Input dimasking (`*`) dan dikirim melalui pipa `stdin` tertutup.
- **CLI**: jalankan `python3 manager/socctl.py gemini set-key [--verify] [--restart-workers]` (prompt tersembunyi `getpass`) atau `--stdin` untuk otomasi non-interaktif. Argumen key mentah pada baris perintah ditolak secara fail-closed agar tidak bocor di `ps`/`/proc`.
- **Validasi & Penulisan Atomik**: format key divalidasi ketat (`20–256` karakter alfanumerik/`._-`, menolak spasi/placeholder), diuji opsional ke endpoint `models.list()` (`--verify`) sebelum menyentuh disk, ditulis secara atomik (`fcntl.flock` + `mkstemp` + `chmod 0600` + `fsync` + `os.replace`) dengan mempertahankan komentar serta variabel lain di `shared/.env`, lalu langsung memicu hot-reload `resolve_live_gemini_api_key()`.
- **Audit Sidik Jari**: riwayat rotasi dicatat secara append-only berizin `0600` di `shared/audit_logs/gemini_key_rotation_audit.jsonl` hanya menggunakan fingerprint SHA-256 12-hex (`previous_fingerprint` → `new_fingerprint`, `secrets_disclosed: false`).

## Feature flags & Migrasi Otomatis

File persistent: `shared/control/feature_flags.json`. Penulisan menggunakan file lock, atomic replace, permission terbatas, revision, config hash, backup, dan audit append-only. Pembacaan oleh viewer menggunakan mode **`read_only=True`** sehingga tidak pernah menulis file `.tmp` atau memicu migrasi disk saat melayani endpoint `GET`. Flag usang seperti `documentation_viewer` (dipensiunkan di `v0.4.0`) dimigrasikan dan dibersihkan otomatis saat `load()` oleh operator maupun `resume` tanpa mengganggu profil aktif. Pada profil `FULL_AUTOMATION`, rekonsiliasi penutupan otomatis (`human_analysis_reconcile`) aktif sehingga tiket berstatus `False Incident` tetap ditutup otomatis ke `Done` beserta penutupan alert SIEM meskipun field `Analysis Result` pada Jira kosong.

## Configured vs effective

- **Configured ON:** operator meminta fitur aktif.
- **Effective ON:** seluruh dependency terpenuhi.
- **Blocked:** diminta ON tetapi dependency tidak tersedia.
- **Not applicable:** tidak relevan karena upstream OFF.
- **Unavailable:** konfigurasi aktif tetapi provider/service gagal.

## Dependency penting

Gemini memerlukan SIEM retrieval dan privacy sanitization. Local AI detection memerlukan payload SIEM dan privacy pipeline. VT dan kebijakan kolaborasi awan (`sharing_allowlist` / `cloud_collab_allowlist`) menjadi tidak relevan bila SIEM retrieval OFF.

## Permission

`.env`, feature flags, ticket database, dan audit sensitif harus dapat dibaca hanya oleh user service yang berwenang (`0600` untuk file, `0700` untuk direktori sensitif).
