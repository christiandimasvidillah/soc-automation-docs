# Telegram, Status Viewer, dan Portal Dokumentasi

## Notifikasi Telegram (Multi-Topik Forum)

Telegram menerima metadata tiket (`[SOC Automation]` dengan project key dinamis dari `JIRA_PROJECT_KEY`) dan ringkasan hasil analisis yang telah melewati filter privasi output (`sanitize_ai_output()`), lengkap dengan dukungan opsional 4 thread ID forum supergroup (`TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, dan `TELEGRAM_TOPIC_OPS_HEALTH`):

- **False Positive Terkonfirmasi (Playbook / Cloud Collab Allowlist / AI)**: Mengirimkan ringkasan penutupan otomatis setelah custom field Analysis Result Jira diperbarui dan tiket bertransisi `False Incident → Done`.
- **`MANUAL REVIEW REQUIRED`**: Menjadi satu-satunya kanal pengiriman ringkasan hasil analisis ke analis SOC karena custom field Analysis Result di Jira sengaja tidak ditulis/diubah agar tiket di `Waiting for User Confirmation` tetap bersih. Seluruh alamat IP, email, URL internal, token placeholder sanitizer, maupun pola rahasia disanitasi/ditahan secara fail-closed sebelum dikirim ke Telegram.
- **Intake-only**: Menyatakan secara eksplisit bahwa pengambilan SIEM dan analisis AI dinonaktifkan oleh profil aktif.

## Status Web Viewer

Menampilkan Workers, Feature & AI Health, Service Health, Ticket Processing, Timeline, History, dan Safety di `http://127.0.0.1:8765` (strict read-only, identitas **Gemini · Antigravity Edition** · *Architected by Dimas Vidillah Christian*). Tidak pernah menampilkan raw SIEM, prompt, token, atau secret.

## Portal Dokumentasi Resmi (GitHub Pages)

Mulai **`v0.4.0`**, server dokumentasi lokal pada runtime (`soc_docs_server.py` / port `8766` / `docs_static/`) telah dipensiunkan permanen untuk memperkecil permukaan layanan runtime dan ukuran paket instalasi. Dokumentasi resmi dwibahasa (Indonesia & Inggris) disajikan terpusat melalui GitHub Pages di **https://christiandimasvidillah.github.io/soc-automation-docs/** dan tautannya dapat dilihat langsung dari TUI (**`[7] Viewer & Documentation`** atau **`[H]`**) maupun CLI (`python3 manager/socctl.py docs`).
