# Ikhtisar Portofolio

SOC Automation adalah proyek portofolio cybersecurity automation yang menggabungkan operasi SOC, workflow engineering, privacy engineering, AI safety, observability, dan secure release engineering.

## Tujuan

- Mengurangi pekerjaan triage yang repetitif.
- Menjaga konsistensi Jira dan SIEM workflow.
- Mencegah raw evidence sensitif dikirim langsung ke external AI.
- Mencegah duplicate processing melalui persistent lock dan idempotency.
- Menyediakan keputusan yang dapat ditelusuri melalui audit dan history.
- Membuat update, rollback, dan distribusi installer dapat direproduksi.

## Prinsip desain

### Fail closed

Query gagal, identity ambigu, privacy gate blocked, candidate expired, atau live state tidak sesuai menghasilkan manual review.

### Deterministic first

Python melakukan sanitasi utama. Local AI hanya mencari residual yang terlewat dan tidak menggantikan sanitizer.

### Operator controlled

Profile, feature, action mode, update, backup, rollback, diagnostics, dan installer build dikelola melalui TUI.

### Observable dan auditable

Master, worker, service, queue, ticket stage, provider, mode, circuit breaker, logs, audit, dan history dapat diperiksa.

## Skill yang diperlihatkan

Python, Linux/WSL, curses TUI, REST API, Jira, SIEM, Local AI, Gemini, SQLite, background services, tmux, systemd user services, blue/green operations, privacy gate, secure package distribution, GitHub Pages, GitHub Releases, dan dokumentasi bilingual.
