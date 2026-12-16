# Feature dan AI Control Center

## Fitur individual

- `jira_polling`: pencarian dan intake tiket.
- `siem_retrieval`: pengambilan raw alert ke lease `Zone A`.
- `privacy_sanitization`: sanitasi deterministik dan privacy gate (*fail-closed*).
- `local_ai_detection`: discovery path sensitif oleh Local AI.
- `playbook_engine`: evaluasi deterministik **Automated Playbook Engine** di atas `safe_payload` untuk finalisasi False Positive hemat token sebelum Gemini dipanggil.
- `gemini_analysis`: analisis AI cloud setelah privacy gate (dilewati otomatis bila Playbook aktif cocok penuh tanpa blocker).
- `virustotal_enrichment`: reputasi destination IP publik.
- `sharing_allowlist`: evaluasi kebijakan kolaborasi awan multi-provider (`cloud_collab_allowlist`: *Google Workspace Drive* & *SharePoint/OneDrive*) terhadap identitas/domain terverifikasi.
- `human_analysis_reconcile`: rekonsiliasi keputusan disposisi manusia.
- `soc_learning_observer`: pencatatan observasi pembelajaran non-mutasi.
- `telegram_notification`: notifikasi operator via Telegram.
- `status_web_viewer`: status viewer lokal (`127.0.0.1:8765`, strict read-only).
- `jira_assignee_takeover`: kontrol pengambilalihan tiket Jira yang sudah dimiliki analis lain (default `OFF`; penjagaan ketat Opsi A lintas Intake, Disposition, dan Auto-FP `Waiting`).

> **Catatan `v0.4.0`**: Layanan lokal `documentation_viewer` (`:8766`) telah dipensiunkan permanen dan dimigrasikan keluar dari `feature_flags.json`. Seluruh dokumentasi resmi diakses melalui GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/` atau `socctl.py docs`).

## Resolusi Hybrid Hemat Token & Perilaku Manual Review (Gemini · Antigravity Edition)

1. **Playbook First → Gemini Fallback**: Saat `playbook_engine` efektif (`ON`), sistem mengevaluasi Playbook `ACTIVE` terlebih dahulu pada `safe_payload`. Hanya jika cocok penuh (`confidence >= min_confidence`, tanpa blocker, lolos `_classify_fp_decision()`), Gemini dilewati (`TOKEN_SAVING_PLAYBOOK_MATCH`), `FALSE POSITIVE:` disimpan ke field Analysis Result Jira, dan tiket ditutup (`False Incident → Done` + SIEM close).
2. **Dependency Cascade**: Bila `jira_polling`, `siem_retrieval`, atau `privacy_sanitization` bernilai `OFF`, maka `playbook_engine` otomatis diblokir fail-closed beserta alasan root-cause yang akurat. `playbook_engine` tetap dapat berjalan meskipun `gemini_analysis` dimatikan (mode deterministik nol-token).
3. **Aturan `MANUAL REVIEW REQUIRED`**: Bila hasil akhir adalah `MANUAL REVIEW REQUIRED` (baik dari AI, Playbook saat Gemini `OFF`, penahanan `output_privacy`, maupun penolakan safety gate), field Analysis Result di Jira **tidak ditulis/diupdate**, tiket tetap di `Waiting for User Confirmation`, dan ringkasan yang telah disanitasi dikirim via Telegram.

## Gemini API & Model Center (Rotasi Key & Live Quota Probe)

Melalui **`[F] Feature Control Center` → `Gemini API & Model Center`** (atau CLI `socctl.py gemini ...`), operator dapat mengelola kredensial dan memantau kesehatan model tanpa mengekspos API key:

- **`gemini status`**: menampilkan status konfigurasi kredensial, `key_fingerprint` (12-hex SHA-256), izin file `shared/.env` (`0600`), urutan rotasi model utama/fallback, serta status circuit/cooldown runtime.
- **`gemini probe` (Zero-Token Discovery)**: memanggil `models.list()` secara live untuk memetakan daftar model aktif pada akun yang mendukung `generateContent` terhadap rantai kandidat SOC (`AVAILABLE` vs `NOT_LISTED`).
- **`gemini probe --generate` (Live Quota/Readiness Ping)**: menjalankan uji kesiapan hemat token pada model kandidat dan mengklasifikasikan status secara presisi menjadi `READY`, `QUOTA_LIMITED` (`429`), `OVERLOADED` (`503`), `UNAVAILABLE` (`404`), atau `AUTH_INVALID` (`401`/`403`) dengan redaksi rahasia penuh.
- **`gemini set-key` & `gemini audit`**: merotasi `GEMINI_API_KEY` via input tersembunyi (`getpass`/`--stdin`), menulis atomik `0600` ke `shared/.env`, memicu hot-reload client, dan meninjau riwayat sidik jari rotasi.

## Auto-Quarantine 24 Jam untuk Model Gemini 404 (`v1.2.0`)

Mulai **`v1.2.0`**, `gemini_manager.py` memisahkan error `404` / `NOT_FOUND` (`_is_model_not_found_error`) dari error sementara lain:

- **Karantina Persisten Atomik `0600`**: Model yang mengembalikan `404` / `NOT_FOUND` disimpan ke `<SOC_ROOT>/shared/gemini_model_quarantine.json` (`tempfile` + `chmod 0600` + `os.replace`) dengan TTL `86400` detik (`quarantined_at`, `expires_at`, `reason`, `alert_sent_at`), dilewati dalam `_discover_models()` maupun `_ordered_usable_models()` hingga `time.time() >= expires_at`, lalu pulih otomatis ketika jendela 24 jam berakhir.
- **Observabilitas Strictly Read-Only (`0-write`)**: `get_rotation_snapshot()` dan `ai_health.snapshot(..., read_only=True)` mengekspos `quarantined_models` beserta `remaining_ttl_seconds` serta menyaring model terkarantina dari daftar kandidat aktif tanpa menulis ke disk.
- **1x Operational Alert Tersanitasi**: Mengirimkan maksimal 1 notifikasi Telegram per model per jendela 24 jam (`code="GEMINI_MODEL_QUARANTINED_404"`, `component="gemini_manager"`, `severity="WARNING"`, `fingerprint=f"gemini_404:{model_name}"`, `dedupe_seconds=86400`) berisi `model` & `quarantine_hours=24` tanpa menghambat rotasi fallback jika pengiriman alert gagal.

## Profile

### FULL_AUTOMATION
Seluruh pipeline utama termasuk `human_analysis_reconcile` aktif (`playbook_engine` dan `soc_learning_observer` tetap opt-in `OFF` hingga diaktifkan secara eksplisit).

### JIRA_INTAKE_ONLY
Jira polling, assignment, transition, dan Telegram aktif; SIEM, Local AI, Playbook, Gemini, VT, dan sharing policy `OFF`.

### PRIVACY_LOCAL_AI_ONLY
SIEM, sanitizer, privacy gate, dan Local AI aktif; Playbook auto-close dan Gemini `OFF`.

### AI_ANALYSIS_NO_AUTO_ACTION
Analisis AI berjalan, tetapi tindakan penutupan otomatis (`playbook_engine`) dinonaktifkan; operator menjadi decision owner.

### HUMAN_DISPOSITION_AUTO_RECONCILE
Fokus pada sinkronisasi disposisi manusia terverifikasi tanpa analisis AI baru.

### IDLE_NON_MUTATING
Menjaga `SocMaster`, worker `Blue`/`Green`, dan `status_web_viewer` tetap menyala serta sehat (`healthy`/`ready`) untuk diagnostik live maupun hot-reload, sembari membungkam seluruh aksi mutasi pada tiket Jira, alert SIEM, notifikasi Telegram (termasuk operational alerts), `playbook_engine`, `autofp`, dan `human_analysis_reconcile`. Profil aktif sebelumnya disimpan otomatis (`0600`) untuk dipulihkan lewat `resume`.

### MAINTENANCE_SAFE_MODE
Seluruh pipeline intake/AI/auto-action dinonaktifkan untuk maintenance.

### CUSTOM
Hasil toggle individual. Wajib periksa effective reason pada Feature & AI Dashboard.

## AI & Playbook status

Local AI menampilkan provider, model, endpoint, reachability, dan mode. Gemini menampilkan preferred model, allowed models, mode, credential configured, `key_fingerprint` non-rahasia, dan availability—tanpa pernah mencetak API key. Panel Playbook menampilkan jumlah panggilan Gemini yang dihemat (`gemini_calls_avoided`) dan jumlah skip update Jira pada manual review.
