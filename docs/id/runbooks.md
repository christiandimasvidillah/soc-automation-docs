# Runbook Operasional dan Gangguan

## Pengelolaan Automated Playbook Engine

1. **Membuat / Menambang Kandidat**: Jalankan **Playbook Engine Center → Generate candidates from sanitized audits** (mode dry-run terlebih dahulu) pada direktori `*_sanitized.json`. Jangan pernah menggunakan file `*_raw.json`.
2. **Menambahkan Blockers Wajib**: Sebelum mengaktifkan kandidat (`CANDIDATE`), tambahkan kondisi `blockers` spesifik (misal akun berprivilese, port administrasi jarak jauh, indikator threat intel) melalui `playbook_manager.py update <id> --file <json>`.
3. **Uji Sintetis & Aktivasi**: Uji aturan dengan `socctl.py playbook test --synthetic` atau file `*_sanitized.json`, lalu jalankan `Approve` di TUI/CLI dan pastikan flag `playbook_engine` bernilai `ON`.
4. **Penanganan Blocker / Confidence Rendah**: Bila metrik menampilkan `blocked` atau `confidence_below_threshold`, tinjau tiket di `Waiting for User Confirmation` terlebih dahulu sebelum menyesuaikan bobot kondisi; jangan menurunkan `min_confidence` di bawah batas bukti yang aman.

## Triage Tiket `MANUAL REVIEW REQUIRED`

Ketika keputusan akhir adalah `MANUAL REVIEW REQUIRED`, sistem sengaja **tidak menulis** custom field Analysis Result di Jira dan membiarkan tiket tetap di `Waiting for User Confirmation`. Gunakan notifikasi Telegram yang diterima untuk melihat alasan penahanan/analisis awal, periksa bukti SIEM/audit lokal bila diperlukan, lalu tetapkan disposisi analis di Jira.

## Jira unavailable
Aktifkan circuit breaker behavior, jangan spam retry, periksa credential/network/rate limit, pulihkan, lalu verifikasi recovery alert.

## SIEM unavailable
Gunakan `JIRA_INTAKE_ONLY` bila intake tetap dibutuhkan. Jangan menghasilkan analisis tanpa evidence.

## Local AI unavailable
Jika policy memungkinkan, nonaktifkan Local AI dan gunakan deterministic sanitizer; jika tidak, pindah ke intake-only.

## Gemini unavailable
Jika `playbook_engine` aktif, tiket yang cocok penuh dengan Playbook `ACTIVE` tetap dapat diselesaikan otomatis tanpa Gemini, sementara tiket lain tetap di `Waiting for User Confirmation` ketika `gemini_analysis` dinonaktifkan.

## Ticket stuck
Gunakan Observability/Stuck Report, periksa lease/cooldown/failure, retest privacy bila terkait, lalu reprocess setelah root cause selesai.

## Viewer gagal
Periksa service/tmux, bind `127.0.0.1`, port, output log, restart viewer, dan hard refresh.
