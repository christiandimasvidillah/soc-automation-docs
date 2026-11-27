# Integrasi Jira & SIEM

## Intake Jira

1. Menjalankan pencarian tiket aktif sesuai konfigurasi JQL.
2. Mengekstrak ticket key, status, assignee, ringkasan, dan referensi alert.
3. Menetapkan tiket Open/L1/Waiting ke akun otomasi bila diperlukan dan mengunci lease persisten.
4. Menormalisasi alur status menuju `Waiting for User Confirmation` sebelum analisis berjalan.

## Kebijakan penulisan Analysis Result Jira (v5.32.0)

- **Keputusan `FALSE POSITIVE:` terverifikasi**: Ditulis ke custom field Analysis Result Jira sebelum menjalankan transisi `False Incident → Done` dan penutupan alert SIEM. Apabila field Analysis Result tidak tersedia pada layar Jira, sistem tetap melanjutkan penutupan otomatis selama seluruh safety gate telah terpenuhi.
- **Keputusan `MANUAL REVIEW REQUIRED:`**: Sistem **melewati penulisan** ke custom field Analysis Result di Jira agar kolom tetap bersih bagi analis, mempertahankan status `Waiting for User Confirmation`, dan mengirimkan penjelasan tersanitasi melalui Telegram saja.

## Auto-close pada `FULL_AUTOMATION` saat Analysis Result kosong

Ketika analis meninjau tiket `Waiting for User Confirmation` (dengan field Analysis Result kosong) lalu memindahkannya ke `False Incident`, poller `FULL_AUTOMATION` dan layanan `Human Disposition Auto-Reconcile` secara otomatis memvalidasi kepemilikan assignee (`STATUS_ASSIGNEE_CONFIRMED`) serta identitas alert, menutup alert di SIEM, memverifikasi status SIEM `closed`, lalu mentransisikan tiket Jira ke `Done`.
