# Referensi TUI (v1.32.3 · Gemini · Antigravity)

## Navigasi umum

Gunakan tombol panah atau pintasan papan ketik (`1–9`, `P`, `F`, `H`, `0/Q`) pada terminal interaktif untuk mengelola seluruh siklus hidup platform.

## Dashboard (`[1]`)

Menampilkan versi Runtime (`5.33.3`) dan TUI (`1.32.3 · Gemini · Antigravity`), slot aktif Blue/Green, kesehatan SocMaster, worker, layanan pendukung, profil fitur, serta status Local AI dan Gemini (termasuk `key_fingerprint` non-rahasia).

## Gemini API & Model Center (`[F]` / `[6] Diagnostics`)

Pusat pengelolaan kredensial dan kesiapan model Gemini tanpa pernah mengekspos isi `shared/.env`:

- **Gemini credential & rotation status**: menampilkan status kredensial, `key_fingerprint` SHA-256 12-hex, izin `shared/.env` (`0600`), serta urutan rotasi model berjenjang.
- **Live Gemini model discovery**: menjalankan `models.list()` nol-token untuk memverifikasi ketersediaan model pada akun.
- **Live Gemini quota/readiness probe (`--generate`)**: menjalankan uji kesiapan hemat token (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`).
- **Update/rotate `GEMINI_API_KEY` (hidden input)** & **Audit history**: merotasi key melalui prompt bermasking (`0600` atomik + hot-reload) serta memeriksa riwayat sidik jari rotasi.

```bash
python3 manager/socctl.py --root ~/SOC-Automation gemini status
python3 manager/socctl.py --root ~/SOC-Automation gemini probe --generate --max-models 4
python3 manager/socctl.py --root ~/SOC-Automation gemini set-key --verify --restart-workers
python3 manager/socctl.py --root ~/SOC-Automation gemini audit
```

## Playbook Engine Center (`[P]`)

Pusat kendali **Automated Playbook Engine** untuk evaluasi False Positive hemat token:

- Status engine & status efektif flag `playbook_engine`.
- Daftar seluruh playbook dan daftar kandidat non-aktif (`CANDIDATE`).
- Inspeksi definisi aturan (`all_of`, `supporting`, `blockers`, `min_confidence`, `rationale`).
- Uji evaluasi dry-run menggunakan alert sintetis bawaan (`--synthetic`) atau file `*_sanitized.json`.
- Pembuatan kandidat aturan dari audit tersanitasi dan ringkasan metrik penghematan token (`gemini_calls_avoided`, `runtime_manual_review_jira_skips`).
- Persetujuan (`approve`), pengaktifan (`enable`), dan penonaktifan (`disable`) aturan secara teraudit.

## CLI `socctl.py playbook`

```bash
python3 manager/socctl.py --root ~/SOC-Automation playbook status
python3 manager/socctl.py --root ~/SOC-Automation playbook list
python3 manager/socctl.py --root ~/SOC-Automation playbook candidates
python3 manager/socctl.py --root ~/SOC-Automation playbook test --synthetic
python3 manager/socctl.py --root ~/SOC-Automation playbook generate-candidates --source-dir ~/SOC-Automation/shared/audit_logs --tickets TICKET-1,TICKET-2 --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook metrics
```

## Runtime Control, Update Manager, Diagnostics, Maintenance & Feature Control (`[F]`)

Mengelola restart/cutover/Start ALL/Graceful Stop ALL, inspeksi dan penerapan patch transaksional, pembaruan Manager/TUI atomik, kualifikasi rilis, pemindaian rahasia, pembuatan Safe Full Installer, serta pengaturan profil fitur.
