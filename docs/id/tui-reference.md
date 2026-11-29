# Referensi Lengkap TUI (v0.4.0 · Gemini · Antigravity Edition)

## Identitas Header, Sesi `tmux`, & Versi Terpadu

SOC Control TUI **0.4.0** (`epoch: 2`) membawa identitas **Gemini · Antigravity Edition** (*Architected by Dimas Vidillah Christian*) dalam satu nomor versi semantik terpadu bersama Runtime dan `socctl.py`, sambil menjaga kompatibilitas migrasi/rollback lintas-epoch dari lini stabil **5.33.3**. Layanan supervisor berjalan pada sesi `tmux` **`soc-antigravity`** dan secara otomatis membersihkan sesi warisan `soc-bot` saat start/stop.

## Dashboard

Menampilkan versi terpadu (`v0.4.0 · Gemini · Antigravity Edition`), active slot, SocMaster, worker blue/green, PID, heartbeat, Status Web Viewer (`:8765`), feature profile/revision, Local AI, serta Gemini. Dashboard bersifat read-only. Menu **`[7] Viewer & Documentation`** dan **`[H]`** menampilkan kontrol Status Web Viewer serta URL dokumentasi resmi GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`).

## Playbook Engine Center (`[P]` / Diagnostics / Maintenance)

Pusat kendali **Automated Playbook Engine** untuk evaluasi False Positive hemat token:

- **Show Playbook Engine status & feature flag**: Menampilkan jumlah playbook (`ACTIVE`, `CANDIDATE`, `DISABLED`), jumlah `active_usable`, dan status efektif flag `playbook_engine`.
- **List all playbooks / List candidate playbooks**: Menampilkan daftar seluruh aturan maupun kandidat non-aktif hasil penambangan audit.
- **Inspect playbook definition**: Menampilkan JSON lengkap kondisi `all_of`, `supporting`, `blockers`, `min_confidence`, dan `rationale`.
- **Run synthetic / sanitized evaluation test**: Menguji playbook secara dry-run menggunakan fixture alert sintetis bawaan (`--synthetic`) atau file `*_sanitized.json` (menolak `*_raw.json`, `.env`, `*.sqlite3`, `*.db`).
- **Generate candidates from sanitized audits**: Menambang pola teknis berulang dari `*_sanitized.json` berdasarkan tiket False Positive terverifikasi dan menyimpannya sebagai `CANDIDATE` (`enabled=false`).
- **Token-saving & AI-skip metrics summary**: Menampilkan `gemini_calls_avoided`, `auto_closed_by_playbook`, `near_miss_by_playbook`, serta penghitung event runtime (`runtime_token_saving_skips`, `runtime_manual_review_jira_skips`).
- **Approve / enable / disable playbook**: Mengelola siklus hidup playbook secara teraudit dengan konfirmasi eksplisit.

## CLI `socctl.py`

Selain perintah `status`, `restart`, `stop`, `privacy`, dan `mode`, `socctl.py` menyediakan:

```bash
python3 manager/socctl.py --root ~/SOC-Automation docs
python3 manager/socctl.py --root ~/SOC-Automation privacy status
python3 manager/socctl.py --root ~/SOC-Automation playbook status
python3 manager/socctl.py --root ~/SOC-Automation playbook list
python3 manager/socctl.py --root ~/SOC-Automation playbook candidates
python3 manager/socctl.py --root ~/SOC-Automation playbook test --synthetic
python3 manager/socctl.py --root ~/SOC-Automation playbook generate-candidates --source-dir ~/SOC-Automation/shared/audit_logs/sanitized --tickets SOC-1,SOC-2 --dry-run
python3 manager/socctl.py --root ~/SOC-Automation playbook metrics
python3 manager/socctl.py --root ~/SOC-Automation gemini status
python3 manager/socctl.py --root ~/SOC-Automation gemini probe --generate --max-models 5
python3 manager/socctl.py --root ~/SOC-Automation gemini set-key --verify
python3 manager/socctl.py --root ~/SOC-Automation gemini audit
```

## Gemini API & Model Center (`[F]` Feature Control Center & `[6]` Diagnostics)

Menyediakan inspeksi fingerprint kredensial non-rahasia, live discovery daftar model teks aktif (`0` token generasi), uji kesiapan kuota model prioritas (`READY` / `429` / `503`), rotasi `GEMINI_API_KEY` dengan input tersembunyi (disimpan atomik `0600` ke `shared/.env` + hot-reload), serta riwayat audit rotasi key.

## Runtime Control, Update Manager, Diagnostics, Viewer, Release & Maintenance

- **Runtime Control**: Restart Active Worker, Stop Automation, Cut Over to Standby, Start All (`soc-antigravity`), Graceful Stop All.
- **Update Manager**: Maintenance readiness, Dry-run/Apply Release Patch, Apply Manager/TUI Update, Backup & Verification, Release Qualification Gate.
- **Feature Control Center (`[F]`)**: Mengatur profil operasi (termasuk `IDLE_NON_MUTATING`) dan toggle fitur individual termasuk `playbook_engine` serta menampilkan metrik penghematan token Playbook.
