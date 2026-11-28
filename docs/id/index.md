# Beranda

Dokumentasi ini menjelaskan SOC Automation dari sudut pandang pengguna baru, operator, reviewer portofolio, dan maintainer.

## Status rilis saat ini

- Runtime: **v5.33.3** (*Gemini · Antigravity Upgrade*)
- Manager/TUI: **v1.32.3** (*Gemini · Antigravity*)
- Full Installer: **v5.33.3**
- Channel: **Stable**
- Acceptance root default: **PASS**
- Acceptance custom root: **PASS**

## Jalur membaca yang disarankan

1. Baca **Ikhtisar** untuk memahami masalah yang diselesaikan.
2. Baca **Arsitektur** untuk memahami control plane, data plane, state, dan integrasi.
3. Ikuti **Instalasi** untuk verifikasi package, instalasi default/custom root, konfigurasi, dan commissioning.
4. Pelajari **Referensi TUI** sebelum menjalankan service atau action engine.
5. Gunakan **Operasi Harian**, **Runbook**, dan **Troubleshooting** selama penggunaan.
6. Baca **Keamanan**, **Validasi**, **Known Issues**, dan **Riwayat Versi** sebelum upgrade atau publikasi release.

## Alur utama

```text
Jira intake
→ assignment dan persistent lock
→ feature snapshot
→ SIEM evidence (jika effective ON)
→ sanitasi deterministik
→ Local AI residual detection
→ privacy gate
→ sharing allowlist / Automated Playbook Engine (hemat token)
→ Gemini tiered reasoning/Flash analysis (jika diizinkan dan belum cocok Playbook)
→ output privacy dan fail-closed decision gate
→ Jira / SIEM / Telegram
→ audit, history, dan health
```

> Ketidakpastian, identity mismatch, privacy failure, Playbook blocker, atau partial state selalu berakhir pada manual review, bukan automatic close.
