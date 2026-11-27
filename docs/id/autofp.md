# Playbook, Auto-FP & Rekonsiliasi

## Automated Playbook Engine (v5.32.0)

Mesin deterministik hemat token untuk menyelesaikan pola False Positive berulang tanpa memanggil cloud AI:

- **Urutan evaluasi fail-closed**: Memeriksa `blockers` terlebih dahulu, memvalidasi seluruh kondisi wajib `all_of`, lalu menghitung bobot `supporting` terhadap ambang `min_confidence` (bawaan `0.90`).
- **Siklus hidup kandidat**: Kandidat aturan yang ditambang dari audit tersanitasi disimpan sebagai `CANDIDATE` (`enabled=false`) di `shared/playbooks/playbooks.json` hingga disetujui secara eksplisit oleh analis.
- **Audit penuh**: Setiap perubahan definisi dan setiap evaluasi tiket dicatat pada log audit terpisah dengan fingerprint SHA-256 payload.

## Background Auto-FP

Mendukung mode bertahap `DISABLED`, `SHADOW`, `APPROVAL`, `LIMITED`, dan `GLOBAL` dengan pengikatan identitas tiket, batas laju per jam/hari, dan circuit breaker otomatis.

## Human Disposition Auto-Reconcile

Menyelaraskan disposisi tiket (`False Incident`, `False Positive`, `Valid Threat`, `Valid Incident`) dengan penutupan alert SIEM dan transisi akhir Jira `Done` menggunakan lock per tiket, jadwal retry eksponensial bila verifikasi SIEM tertunda, serta dukungan penuh untuk tiket dengan field Analysis Result kosong pada mode `FULL_AUTOMATION`.
