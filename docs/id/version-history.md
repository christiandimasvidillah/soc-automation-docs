# Riwayat Versi

## v5.33.3 | Manager/TUI v1.32.3 — Gemini · Antigravity Patch

- Menambahkan **Idle / Non-Mutating Mode (`IDLE_NON_MUTATING`)** pada `feature_control.py`, TUI **v1.32.3** (`[F] Feature Control Center`), dan `socctl.py mode {status,idle,resume}` agar worker tetap menyala dan `healthy`/`ready` untuk diagnostik live serta hot-reload sembari membungkam seluruh mutasi terhadap tiket Jira, alert SIEM, notifikasi Telegram, `playbook_engine`, `autofp`, dan `reconcile`.
- Menyimpan profil aktif terakhir secara atomik (`0600` `last_active_profile.json`) sehingga operator dapat memulihkan profil sebelumnya melalui satu aksi `resume`.

## v5.33.2 | Manager/TUI v1.32.2 — Gemini · Antigravity Patch

- Menambahkan **Offline / Stopped-Safe Deploy Mode** (`deploy_manager.py`, `maintenance_readiness.py`, `socctl.py deploy` / `restart --if-running`) agar pembaruan paket runtime maupun Manager/TUI tetap berjalan secara transaksional (backup `0600` + `py_compile` + peralihan atomik `current` + rollback offline otomatis) saat layanan sedang berhenti (*stopped*), sambil tetap menjaga keamanan `in_flight == 0` dan graceful restart saat layanan sedang menyala (*online*).
- Memperbarui `Apply Manager/TUI update` pada TUI **v1.32.2 (`Gemini · Antigravity`)** agar memperbarui seluruh skrip manager dalam `manifest.json` secara atomik dengan backup `.before-*` berizin `0600`.

## v5.33.1 | Manager/TUI v1.32.1 — Gemini · Antigravity Patch

- Memperbaiki **Live Gemini Readiness Probe (`socctl.py gemini probe --generate`)** pada `gemini_key_manager.py` agar model kelas reasoning (`gemini-4-hydrogen`, `gemini-4-carbon`, `gemini-4-neon`, `gemini-4-argon`, `gemini-3.1-pro-preview`, `gemini-pro-latest`) menerima alokasi `max_output_tokens=1024` (Flash `256`), timeout `60s`, serta `thinking_config` minimal (`LOW` / `MINIMAL` bila didukung SDK `google-genai`), sehingga internal thinking token tidak lagi menghabiskan kuota output dan model aktif terbaca akurat sebagai `READY` (bukan `EMPTY_RESPONSE`).
- Menambahkan fallback aman satu kali bila bentuk `thinking_config` ditolak endpoint atau terpotong `MAX_TOKENS`, tanpa pernah mengulang error kuota/autentikasi/overload (`429`/`503`/`404`/`401`), serta menyelaraskan Manager/TUI ke **v1.32.1 (`Gemini · Antigravity`)**.

## v5.33.0 | Manager/TUI v1.32.0 — Gemini · Antigravity Upgrade

- Menambahkan **Safe Hidden-Input `GEMINI_API_KEY` Rotation** (`gemini_key_manager.py`, `socctl.py gemini set-key`) dengan prompt tersembunyi `getpass`/`--stdin`, validasi format ketat & verifikasi live opsional (`--verify`) sebelum mutasi disk, penulisan atomik `0600` ke `shared/.env` (`fcntl.flock` + `fsync` + `os.replace`), hot-reload `resolve_live_gemini_api_key()` seketika, serta audit sidik jari SHA-256 12-hex (`secrets_disclosed: false`).
- Menambahkan **Live Gemini Model & Quota Readiness Probe** (`socctl.py gemini status` / `probe [--generate]`) untuk pemetaan model aktif nol-token (`models.list()`) dan uji kesiapan hemat token (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`) dengan penyensoran rahasia otomatis (`redact_secrets()`).
- Menaikkan Manager/TUI ke **v1.32.0 (`Gemini · Antigravity`)** dengan menu **Gemini API & Model Center** pada `[F] Feature Control Center` dan `[6] Diagnostics`, serta menampilkan `key_fingerprint` non-rahasia pada `ai_health.py`.

## v5.32.0 | Manager/TUI v1.31.0 — Gemini · Antigravity Upgrade

- Menambahkan **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) di atas `safe_payload` (*blockers-first*, `confidence_score >= min_confidence`, penyimpanan atomik `fcntl.flock`, log audit eksekusi, dan penambang kandidat `CANDIDATE` dari `*_sanitized.json`).
- Memperbarui kebijakan **`MANUAL REVIEW REQUIRED`**: tidak menulis/mengupdate custom field Analysis Result di Jira, mempertahankan tiket pada `Waiting for User Confirmation`, dan mengirim ringkasan tersanitasi melalui Telegram saja.
- Mengaktifkan auto-close penuh pada profil `FULL_AUTOMATION` untuk tiket `False Incident → Done` beserta penutupan alert SIEM meskipun field Analysis Result di Jira kosong, dengan tetap menegakkan `STATUS_ASSIGNEE_CONFIRMED` dan seluruh safety gate.
- Memperkuat pemuatan kredensial otoritatif `shared/.env` (`override=True`), hot-reload `GEMINI_API_KEY`, dan rotasi model berjenjang (model kelas Pro/Gemini 4 reasoning sebagai utama dan seri Flash terbaru sebagai fallback).
- Menaikkan Manager/TUI ke **v1.31.0 (`Gemini · Antigravity`)** dengan `[P] Playbook Engine Center` dan subperintah `socctl.py playbook`.

## v5.31.0–v5.31.6

Penyempurnaan Human Disposition Auto-Reconcile, batas worker paralel, kebijakan *retry latest only*, penanganan status SIEM berbasis string, dan penyaringan status terminal pada observabilitas.

## v5.29.0–v5.30.1

Fondasi SOC Learning Store fase 1 & 2 serta sinkronisasi read-only keputusan analis dari changelog Jira.

## v5.27.0-r2 — Portable Full Installation Release

- Runtime v5.27.0 dan Manager/TUI v1.27.11.
- Root-aware launcher, metadata `.installation-root`, simulasi custom-root, dan verifikasi checksum internal.

## v5.26.x–v5.27.0

Fondasi dokumentasi operasional dwibahasa, edisi portofolio GitHub Pages, serta penguatan builder dan pemindai rahasia.

## v5.17–v5.25.x

Unified Feature & AI Control Center, kolaborasi allowlist eksternal, korelasi bukti SMB, Controlled/Background Auto-FP, Start ALL, dan Graceful Stop ALL.
