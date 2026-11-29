# SOC Automation — Manual Operasional Lengkap

> **Bahasa utama:** Indonesia · **Versi dokumentasi:** 0.4.0 (`epoch: 2` · Pre-release menuju `1.0.0`) · **Edisi:** *Gemini · Antigravity Edition* · **Arsitek:** *Dimas Vidillah Christian* (kompatibel lintas-epoch dengan baseline stabil `5.33.3`).

Dokumentasi resmi ini disajikan melalui GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`) sebagai sumber rujukan utama untuk keseluruhan SOC Automation: pemasangan awal, konfigurasi `.env` fail-closed, paket modular `soc_automation/`, Control TUI `0.4.0`, Jira, SIEM, Zero-Standing-Raw Privacy Vault, Local AI, Automated Playbook Engine, kebijakan kolaborasi awan `cloud_collab_allowlist`, Gemini (termasuk rotasi `GEMINI_API_KEY` input tersembunyi & live model/quota probe), Telegram, Auto-FP, worker blue/green pada sesi `tmux` `soc-antigravity`, Status Web Viewer, audit, maintenance, update lintas-epoch, rollback, troubleshooting, pengujian, dan riwayat versi.

## Jalur belajar

1. Baca **Gambaran Sistem** dan **Arsitektur**.
2. Ikuti **Instalasi Automation** untuk pemasangan awal.
3. Lengkapi **Konfigurasi** dan jalankan **Preflight & Readiness**.
4. Gunakan **Referensi TUI** (termasuk `[P] Playbook Engine Center` dan `[7] Viewer & Documentation`) untuk operasi normal.
5. Gunakan **Runbook** ketika terjadi gangguan atau saat meninjau kandidat playbook.

## Batas keamanan

- Jangan memasukkan `.env`, token, API key, raw SIEM JSON (`*_raw.json`), database produksi, attachment tiket, identitas organisasi internal, atau private key ke dokumentasi/audit publik.
- Jangan melewati privacy gate, blocker playbook, atau decision gate `_classify_fp_decision()`.
- Status Web Viewer lokal (`127.0.0.1:8765`) hanya boleh bind ke `127.0.0.1`; layanan lokal Documentation Viewer (`:8766`) telah dipensiunkan di `v0.4.0` dan dialihkan sepenuhnya ke GitHub Pages resmi.
- Operasi normal wajib melalui TUI; command hanya untuk recovery darurat atau otomasi terjadwal yang tervalidasi.
