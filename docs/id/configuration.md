# Konfigurasi

## Kategori konfigurasi

### Kredensial (`shared/.env`)

Kredensial Jira, SIEM, Telegram, Gemini, dan VirusTotal disimpan secara lokal pada `shared/.env` (izin `0600`). Dashboard hanya menampilkan status `CONFIGURED` atau `MISSING` tanpa pernah menampilkan nilai rahasia.

File `shared/.env` dimuat secara **otoritatif** (`override=True`) di atas environment proses warisan (`shell`, `tmux`, maupun `systemd --user`). Pembaruan `GEMINI_API_KEY` dipantau secara dinamis sehingga client Gemini dimuat ulang otomatis dan cache rotasi model direset tanpa risiko *stale credential*.

### Rotasi `GEMINI_API_KEY` Aman (Hidden Input & Atomic `0600`)

Pada v5.33.3 / TUI v1.32.3, pembaruan `GEMINI_API_KEY` dilakukan melalui **`[F] Feature Control Center`** atau **`[6] Diagnostics` → `Gemini API & Model Center`** maupun CLI `python3 manager/socctl.py gemini set-key [--verify] [--restart-workers]` (`getpass` atau `--stdin`; argumen CLI mentah ditolak). Sistem memvalidasi format key secara ketat, menjalankan uji live opsional (`--verify`) secara fail-closed sebelum mengubah disk, menulis `shared/.env` secara atomik (`fcntl.flock` + `chmod 0600` + `fsync` + `os.replace`) tanpa menghapus komentar/variabel lain, memicu hot-reload `resolve_live_gemini_api_key()`, serta mencatat audit append-only berizin `0600` yang hanya menyimpan sidik jari SHA-256 12-hex (`secrets_disclosed: false`).

### Runtime & Rotasi Model AI

Interval polling, JQL, batas waktu, jumlah worker, pemetaan status Jira, retensi audit, serta rotasi model Gemini berjenjang (model kelas Pro/Gemini 4 reasoning sebagai prioritas utama dan seri Gemini 3.x Flash/Flash-Lite sebagai fallback otomatis saat kuota/beban tinggi).

### Feature Control (`shared/control/feature_flags.json`)

Profil operasi, status configured vs effective, dependency cascade, nomor revisi, hash konfigurasi, dan log audit append-only berbasis lock atomik.

## Profil operasi

- `FULL_AUTOMATION`: mengaktifkan pipeline analisis penuh dan rekonsiliasi penutupan otomatis `human_analysis_reconcile` (`playbook_engine` dan `soc_learning_observer` tetap opt-in `OFF` secara bawaan).
- `HUMAN_DISPOSITION_AUTO_RECONCILE`: fokus pada sinkronisasi penutupan tiket/alert berdasarkan disposisi analis tanpa pemanggilan AI baru.
- `JIRA_INTAKE_ONLY`: hanya polling Jira, assignment, normalisasi status, dan notifikasi Telegram.
- `PRIVACY_LOCAL_AI_ONLY`: menjalankan pengambilan SIEM, sanitasi deterministik, Local AI, dan privacy gate tanpa memanggil cloud AI.
- `AI_ANALYSIS_NO_AUTO_ACTION`: menjalankan analisis AI untuk membantu analis tanpa tindakan penutupan otomatis.
- `IDLE_NON_MUTATING`: menjaga `SocMaster`, worker `Blue`/`Green`, dan viewer lokal tetap menyala (`healthy`/`ready`) bagi diagnostik live dan hot-reload, sambil membungkam seluruh mutasi terhadap tiket Jira, alert SIEM, notifikasi Telegram, `playbook_engine`, `autofp`, dan `reconcile` (mendukung pemulihan satu langkah `resume`).
- `MAINTENANCE_SAFE_MODE`: menonaktifkan seluruh fitur selama jendela pemeliharaan.
- `CUSTOM`: kombinasi fitur individual dengan perhitungan dependency otomatis.

## Configured versus effective

Configured mencerminkan pilihan operator, sedangkan Effective adalah status aktual setelah evaluasi dependency dan kebijakan keselamatan. Pastikan memeriksa alasan pemblokiran pada Feature & AI Dashboard setiap kali mengubah profil atau flag individual.
