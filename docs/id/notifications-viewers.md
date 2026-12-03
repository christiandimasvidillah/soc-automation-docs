# Telegram, Status Viewer, dan Portal Dokumentasi

## Notifikasi Telegram (Multi-Topik Forum)

Telegram menerima metadata tiket (`[SOC Automation]` dengan project key dinamis dari `JIRA_PROJECT_KEY`) dan ringkasan hasil analisis yang telah melewati filter privasi output (`sanitize_ai_output()`), lengkap dengan dukungan opsional 4 thread ID forum supergroup (`TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, dan `TELEGRAM_TOPIC_OPS_HEALTH`):

- **False Positive Terkonfirmasi (Playbook / Cloud Collab Allowlist / AI)**: Mengirimkan ringkasan penutupan otomatis setelah custom field Analysis Result Jira diperbarui dan tiket bertransisi `False Incident → Done`.
- **`MANUAL REVIEW REQUIRED`**: Menjadi satu-satunya kanal pengiriman ringkasan hasil analisis ke analis SOC karena custom field Analysis Result di Jira sengaja tidak ditulis/diubah agar tiket di `Waiting for User Confirmation` tetap bersih. Seluruh alamat IP, email, URL internal, token placeholder sanitizer, maupun pola rahasia disanitasi/ditahan secara fail-closed sebelum dikirim ke Telegram.
- **Intake-only**: Menyatakan secara eksplisit bahwa pengambilan SIEM dan analisis AI dinonaktifkan oleh profil aktif.

## SIEM Web Dashboard Lokal (`http://127.0.0.1:8765`)

Menampilkan dashboard tema gelap Antigravity (*strict read-only*, bind ketat ke **`127.0.0.1:8765`**, menolak `0.0.0.0`, identitas **Gemini · Antigravity Edition** · *Architected by Dimas Vidillah Christian*): ringkasan KPI & grafik SVG insiden (volume, severity, rasio False Positive Playbook/Allowlist/AI vs Manual Review), status Workers & Zone A/A-Q/B Privacy Vault, riwayat insiden tersanitasi (`/api/incidents`), panel error/warning terbaru (`/api/alerts`), serta live pipeline & history. Tidak pernah menampilkan raw SIEM, prompt, token, atau PII. Dapat dikontrol melalui `socctl.py dashboard {start,stop,status,open}`, Hub `[1]` TUI, atau pintasan **`[W]`**.

## Portal Dokumentasi Resmi (GitHub Pages)

Mulai **`v0.4.0`**, server dokumentasi lokal pada runtime (`soc_docs_server.py` / port `8766` / `docs_static/`) telah dipensiunkan permanen untuk memperkecil permukaan layanan runtime dan ukuran paket instalasi. Dokumentasi resmi dwibahasa (Indonesia & Inggris) disajikan terpusat melalui GitHub Pages di **https://christiandimasvidillah.github.io/soc-automation-docs/** dan tautannya dapat dilihat langsung dari TUI (**`[7] Viewer & Documentation`** atau **`[H]`**) maupun CLI (`python3 manager/socctl.py docs`).
