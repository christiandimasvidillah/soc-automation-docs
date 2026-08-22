# Manager/TUI v1.27.9 — Custom Root Launcher & Installer Portability Fix

**Status:** Latest Manager/TUI hotfix  
**Runtime compatibility:** v5.27.0 or newer

## Masalah sebelumnya

Launcher `manager/soc-tui` menggunakan root tetap `~/SOC-Automation`, sehingga custom-root installation tetap mencari virtual environment pada root default.

## Perubahan

- Root-aware launcher.
- Dukungan explicit `--root`.
- Dukungan `SOC_AUTOMATION_ROOT`.
- Metadata `.installation-root`.
- Root discovery dari lokasi launcher.
- Pesan error menampilkan effective root.
- Shared-directory initialization.
- Safe Full Installer Builder diperbarui.
- Dokumentasi Indonesia dan English diperbarui.
- Acceptance coverage untuk custom root.

## Dampak runtime

Tidak mengubah Jira, SIEM, privacy pipeline, Local AI, Gemini, Telegram, Auto-FP, ticket processing, atau database.

## Restart

Keluar sepenuhnya dan buka kembali TUI setelah update.
