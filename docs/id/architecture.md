# Arsitektur

## Komponen utama

### Control plane

- **Manager/TUI**: operasi selection-first untuk runtime, service, feature, update, backup, rollback, diagnostics, viewer, maintenance, dan build installer.
- **SocMaster**: mengelola active/standby slot dan worker lifecycle.
- **Feature Control**: menyimpan configured/effective state, profile, revision, dependency reason, dan config hash.
- **Health collectors**: membandingkan state file, PID, process, tmux, port, systemd, heartbeat, dan database.

### Data plane

- **JiraClient**: search, assignment, transition, comment, dan live-state verification.
- **SiemClient**: evidence retrieval, alert identity binding, dan lifecycle action.
- **TicketProcessor**: orchestration, privacy, AI, policy, notification, dan result state.
- **PrivacyManager**: sanitasi deterministik, residual validation, dan privacy decision.
- **Auto-FP / Manual reconciler**: action engines terpisah dengan scope dan guardrail.

## Persistent state

```text
<root>/
├── current -> releases/5.27.0
├── releases/5.27.0/
├── manager/
├── shared/
│   ├── control/
│   ├── logs/
│   ├── audit_logs/
│   ├── workers/
│   └── backups/
├── .venv/
└── .installation-root
```

`current` dipindahkan atomik saat release switch. `.installation-root` membantu launcher menemukan root aktual. Persistent state tidak boleh dimasukkan ke public installer.

## Trust boundaries

1. Raw SIEM evidence tetap pada boundary lokal.
2. Sanitizer deterministik memproses data sebelum external AI.
3. Local AI mendeteksi residual.
4. Privacy gate memblokir payload unsafe.
5. Gemini hanya menerima payload yang lolos gate.
6. Action gate memverifikasi candidate dan live state sebelum perubahan Jira/SIEM.
