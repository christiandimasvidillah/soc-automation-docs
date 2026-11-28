# Feature & AI Control Center

## Mengapa Control Center diperlukan

Layanan yang berjalan belum tentu mengaktifkan seluruh fitur pipeline. Feature & AI Control Center memisahkan pilihan operator, dependency antar-komponen, ketersediaan provider AI, dan status efektif per tiket.

## Daftar fitur terkelola

`jira_polling`, `siem_retrieval`, `privacy_sanitization`, `local_ai_detection`, `playbook_engine`, `gemini_analysis`, `virustotal_enrichment`, `sharing_allowlist`, `human_analysis_reconcile`, `soc_learning_observer`, `telegram_notification`, `status_web_viewer`, dan `documentation_viewer`.

## Resolusi Hybrid Hemat Token & Kebijakan Manual Review (v5.33.3)

1. **Playbook First → Gemini Fallback**: Bila `playbook_engine` bernilai efektif `ON`, aturan Playbook berstatus `ACTIVE` dievaluasi terlebih dahulu pada `safe_payload`. Hanya bila cocok penuh (`confidence_score >= min_confidence` bawaan `0.90`, tanpa blocker, dan lulus `_classify_fp_decision()`), pemanggilan Gemini dilewati (`TOKEN_SAVING_PLAYBOOK_MATCH`), verdict `FALSE POSITIVE:` ditulis ke Jira, dan tiket ditutup otomatis (`False Incident → Done` beserta penutupan alert SIEM).
2. **Dependency Cascade**: Penonaktifan `jira_polling`, `siem_retrieval`, atau `privacy_sanitization` secara otomatis memblokir `playbook_engine` dan `gemini_analysis` secara fail-closed dengan pencatatan alasan sumber yang presisi.
3. **Kebijakan `MANUAL REVIEW REQUIRED`**: Ketika keputusan akhir adalah `MANUAL REVIEW REQUIRED`, sistem **tidak menulis atau memperbarui** custom field Analysis Result di Jira, membiarkan tiket pada status `Waiting for User Confirmation`, dan mengirimkan ringkasan analisis tersanitasi melalui notifikasi Telegram saja.

## Gemini API & Model Center (Rotasi Key & Live Quota Probe)

Melalui **`[F] Feature Control Center` → `Gemini API & Model Center`** maupun `socctl.py gemini {status,probe,set-key,audit}`, operator dapat memverifikasi `key_fingerprint` non-rahasia (12-hex SHA-256), memeriksa daftar model aktif `models.list()` secara nol-token, menjalankan uji kesiapan kuota hemat token (`--generate` yang mengklasifikasikan status `READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, atau `AUTH_INVALID` dengan redaksi rahasia otomatis), serta merotasi `GEMINI_API_KEY` melalui input tersembunyi.

## Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` — v5.33.3)

Melalui **`[F] Feature Control Center` → `Idle / Non-Mutating mode`** atau CLI `python3 manager/socctl.py mode {idle,resume,status}`, operator dapat menjaga worker tetap aktif dan sehat untuk pemeriksaan diagnostik live maupun hot-reload `shared/.env` sementara seluruh mutasi ke Jira, SIEM, Telegram, Playbook Engine, Auto-FP, dan Human Disposition Reconcile dibungkam secara menyeluruh.

## Snapshot per tiket

Saat tiket mulai diproses, revisi fitur dan hash konfigurasi dikunci pada konteks tiket sehingga perubahan profil berikutnya hanya berlaku pada siklus polling dan tiket baru.
