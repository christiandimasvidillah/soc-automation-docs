# Riwayat Versi

## v5.32.0 | Manager/TUI v1.31.0 — Gemini · Antigravity Upgrade

- Menambahkan **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) di atas `safe_payload` (*blockers-first*, `confidence_score >= min_confidence`, penyimpanan atomik `fcntl.flock`, log audit eksekusi, dan penambang kandidat `CANDIDATE` dari `*_sanitized.json`).
- Memperbarui kebijakan **`MANUAL REVIEW REQUIRED`**: tidak menulis/mengupdate custom field Analysis Result di Jira, mempertahankan tiket pada `Waiting for User Confirmation`, dan mengirim ringkasan tersanitasi melalui Telegram saja.
- Mengaktifkan auto-close penuh pada profil `FULL_AUTOMATION` untuk tiket `False Incident → Done` beserta penutupan alert SIEM meskipun field Analysis Result di Jira kosong, dengan tetap menegakkan `STATUS_ASSIGNEE_CONFIRMED` dan seluruh safety gate.
- Memperkuat pemuatan kredensial otoritatif `shared/.env` (`override=True`), hot-reload `GEMINI_API_KEY`, dan rotasi model berjenjang (model kelas Pro/Gemini 4 reasoning sebagai utama dan seri Flash terbaru sebagai fallback).
- Menaikkan Manager/TUI ke **v1.31.0 (`Gemini · Antigravity`)** dengan `[P] Playbook Engine Center` dan subperintah `socctl.py playbook`.

## v5.31.0–v5.31.6

Penyempurnaan Human Disposition Auto-Reconcile, batas worker paralel, kebijakan *retry latest only*, penanganan status SIEM berbasis string, dan penyaringan status terminal pada observabilitas.

## v5.29.0–v5.30.1

Fondasi SOC Learning Store fase 1 & 2 serta sinkronisasi read-only keputusan analis dari changelog Jira.

## v5.27.0-r2 — Portable Full Installation Release

- Runtime v5.27.0 dan Manager/TUI v1.27.11.
- Root-aware launcher, metadata `.installation-root`, simulasi custom-root, dan verifikasi checksum internal.

## v5.26.x–v5.27.0

Fondasi dokumentasi operasional dwibahasa, edisi portofolio GitHub Pages, serta penguatan builder dan pemindai rahasia.

## v5.17–v5.25.x

Unified Feature & AI Control Center, kolaborasi allowlist eksternal, korelasi bukti SMB, Controlled/Background Auto-FP, Start ALL, dan Graceful Stop ALL.
