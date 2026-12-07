# Telegram, Status Viewer, dan Portal Dokumentasi

## Notifikasi Telegram (Multi-Topik Forum)

Telegram menerima metadata tiket (`[SOC Automation]` dengan project key dinamis dari `JIRA_PROJECT_KEY`) dan ringkasan hasil analisis yang telah melewati filter privasi output (`sanitize_ai_output()`), lengkap dengan dukungan opsional 4 thread ID forum supergroup (`TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, dan `TELEGRAM_TOPIC_OPS_HEALTH`):

- **False Positive Terkonfirmasi (Playbook / Cloud Collab Allowlist / AI)**: Mengirimkan ringkasan penutupan otomatis setelah custom field Analysis Result Jira diperbarui dan tiket bertransisi `False Incident → Done`.
- **`MANUAL REVIEW REQUIRED`**: Menjadi satu-satunya kanal pengiriman ringkasan hasil analisis ke analis SOC karena custom field Analysis Result di Jira sengaja tidak ditulis/diubah agar tiket di `Waiting for User Confirmation` tetap bersih. Seluruh alamat IP, email, URL internal, token placeholder sanitizer, maupun pola rahasia disanitasi/ditahan secara fail-closed sebelum dikirim ke Telegram.
- **Intake-only**: Menyatakan secara eksplisit bahwa pengambilan SIEM dan analisis AI dinonaktifkan oleh profil aktif.

## SIEM Security Operations Console Lokal (`http://127.0.0.1:8765`)

Menampilkan konsol operasi SIEM bertema obsidian gelap (*strict read-only* dengan jaminan **0 disk write ke `SOC_ROOT`**, prioritas resolusi folder `viewer_static` lokal sebelum *fallback* ke `SOC_ROOT/current/viewer_static`, label footer **`Console v1.0.3 | Runtime ...`**, bind ketat ke **`127.0.0.1:8765`**, menolak `0.0.0.0`, penanganan disconnect klien senyap, identitas **Gemini · Antigravity Edition** · *Architected by Dimas Vidillah Christian*): *Collapsible Left Navigation Rail* 6 view (*Threat Overview, Discover / Security Events, Live Pipeline, Playbook & Auto-FP, Privacy Vault & Audit, System & Service Health*), *Global Top Query & Time Bar* (`15m`–`All`, *Auto-Refresh* `Off/5s/15s/30s`), 4+ grafik SVG 12-kolom (*Stacked Histogram, Severity Donut, Top Rules/Stages, Disposition Breakdown*), tabel ber-pagination (`15/25/50`, *sorting*) di `/api/events` & `/api/incidents`, serta *Right Flyout Inspector* (`Table View` & `Sanitized JSON`). Tidak pernah menampilkan raw SIEM, prompt, token, atau PII. Dapat dikontrol melalui `socctl.py dashboard {start,stop,status,open}`, Hub `[1]` TUI, atau pintasan **`[W]`**.

## Portal Dokumentasi Resmi (GitHub Pages)

Mulai **`v0.4.0`**, server dokumentasi lokal pada runtime (`soc_docs_server.py` / port `8766` / `docs_static/`) telah dipensiunkan permanen untuk memperkecil permukaan layanan runtime dan ukuran paket instalasi. Dokumentasi resmi dwibahasa (Indonesia & Inggris) disajikan terpusat melalui GitHub Pages di **https://christiandimasvidillah.github.io/soc-automation-docs/** dan tautannya dapat dilihat langsung dari TUI (**`[7] Viewer & Documentation`** atau **`[H]`**) maupun CLI (`python3 manager/socctl.py docs`).

## Telemetri Model Gemini (`v1.0.2`)

- **Notifikasi Telegram**: Baris `Source` menampilkan model aktif secara spesifik (`AI Analysis (Gemini) · <model>`), selain label `Playbook (Non-AI)` dan `Shared Allowlist (Non-AI)`.
- **Web SIEM Console (`/api/ai-models`)**: Tab **Threat Overview** memuat panel **Gemini Model Output Analytics** dengan *dropdown* pilih model (19 model terkonfigurasi), 4 KPI ringkas, grafik SVG perbandingan/rincian output (*False Positive* vs *Waiting* vs *Failed/Blocked*), dan tabel alert per model (tetap `read-only`, `0-write`, dan `secrets_disclosed: false`).

## Kebersihan Antrean Live & Kepatuhan CSP (`v1.0.3`)

- **Filter Antrean Aktif (`/api/tickets` & `active_in_flight`)**: Panel **Live Ticket Processing (`ACTIVE IN-FLIGHT QUEUE`)** menyaring entri berstatus terminal (`COMPLETED`, `DISMISSED`, `FAILED`, `ERROR`, `BLOCKED`, `RETRY_WAIT`, `SIEM_RETRY_WAIT`, `SIEM_RETRY_EXHAUSTED`), stage terminal rekonsiliasi (`HUMAN_RECONCILE_RETRY_WAIT`, dll.) melewati jendela 30 detik, serta proses ber-PID mati (`pid >= 2`, umur > 60 detik) secara *read-only* (`0-write`), sementara jejak audit `FAILED` 30 hari tetap tersimpan utuh di *Retained Pipeline History*.
- **Kepatuhan CSP Ketat**: Seluruh styling panel pada `viewer_static/index.html` dipindahkan ke `viewer_static/app.css` (nol atribut `style=` inline) mengikuti header `Content-Security-Policy` (`style-src 'self'`).
