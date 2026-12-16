# SOC Automation — Manual Operasional Lengkap

> **Bahasa utama:** Indonesia · **Versi dokumentasi:** 1.2.0 (`epoch: 2` · General Availability / GA) · **Edisi:** *Gemini · Antigravity Edition* · **Arsitek:** *Dimas Vidillah Christian* (kompatibel lintas-epoch dengan baseline stabil `5.33.3`).

Dokumentasi resmi ini disajikan melalui GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`) sebagai sumber rujukan utama untuk keseluruhan SOC Automation: pemasangan awal, **All-in-One Configuration Center (`0600`)**, **Anti-Lag Split-Pane 7-Hub TUI `1.2.0`** (cache TTL `7.5s`, `erase()+noutrefresh()/doupdate()`, header `TUI v1.2.0 | Runtime v...`, *Plain-Text Mode* `[T]`, *Sanitized Copy* `[C]`, dan stdlib `.env` fallback), **SIEM Security Operations Console (`127.0.0.1:8765`, pure read-only `0-write`, label `Console v1.2.0 | Runtime ...`, resolusi `viewer_static` lokal-pertama)**, **Playbook Engine, Autonomous Non-AI Miner & Jira FP Backfill (`soc-playbook-miner.service`)**, **Telegram 4-Topics, Interactive Playbook Approval & Remote Control Panel (`TELEGRAM_TOPIC_*`, `soc-control-bot`)**, Zero-Standing-Raw Privacy Vault, Local AI, Gemini (dengan auto-quarantine `404` 24 jam), Auto-FP (dengan strict assignee guard Opsi A lintas semua jalur), worker blue/green (`soc-antigravity`), dan riwayat versi.

## Jalur belajar

1. Baca **Gambaran Sistem** dan **Arsitektur**.
2. Ikuti **Instalasi Automation** (termasuk `scripts/install_windows_launcher.ps1` untuk Windows/WSL).
3. Lengkapi **Konfigurasi** via **All-in-One Config Center (`[3]`)** dan jalankan **Test Connection**.
4. Gunakan **Referensi TUI (7-Hub)** untuk operasi normal dan inspeksi insiden.
5. Gunakan **Runbook** ketika terjadi gangguan atau saat meninjau kandidat playbook.

## Batas keamanan

- Jangan memasukkan `.env`, token, API key, raw SIEM JSON (`*_raw.json`), database produksi, attachment tiket, identitas organisasi internal, atau private key ke dokumentasi/audit publik maupun clipboard sebelum disanitasi.
- Jangan melewati privacy gate, blocker playbook, atau decision gate `_classify_fp_decision()`.
- Status Web Viewer lokal (`127.0.0.1:8765`) hanya boleh bind ke `127.0.0.1`; dokumentasi resmi dipusatkan di GitHub Pages.
- Operasi normal wajib melalui TUI 7-Hub; command `socctl.py` dipakai untuk otomasi/recovery tervalidasi.
