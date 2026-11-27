# Arsitektur

## Komponen utama

### Control plane

- **Manager/TUI (v1.32.2 · Gemini · Antigravity)**: operasi berbasis pilihan untuk runtime, service, feature flags, Gemini API & Model Center (rotasi key tersembunyi & live probe), Playbook Engine Center (`[P]`), update transaksional, backup, rollback, diagnostics, viewer, maintenance, dan pembuatan Full Installer.
- **SocMaster & StandbyWorker**: manajemen active/standby slot Blue/Green, pemuatan kredensial otoritatif dari `shared/.env` saat spawn worker, heartbeat, dan restart budget.
- **Feature Control**: memisahkan configured state, effective state, dependency cascade, profil operasi, nomor revisi, dan hash konfigurasi.
- **Health collectors**: mengkorelasikan state file, PID, proses, tmux, port, systemd user unit, heartbeat, dan integritas SQLite.

### Data plane

- **JiraClient**: pencarian JQL, assignment, transisi status, pembaruan field analisis untuk False Positive terverifikasi, dan verifikasi live state.
- **SiemClient**: pengambilan bukti alert, ekstraksi Alert ID multi-format, penutupan alert, dan verifikasi status penutupan.
- **TicketProcessor**: orkestrasi pipeline, privasi, evaluasi Sharing Allowlist, evaluasi deterministik **Automated Playbook Engine**, rotasi model **Gemini** berjenjang, output privacy gate, dan notifikasi.
- **PlaybookEngine & PlaybookStore**: evaluasi aturan deterministik *blockers-first* secara eksklusif pada `safe_payload` dengan penyimpanan atomik (`fcntl.flock` + `os.replace`) serta generator kandidat `CANDIDATE` dari audit tersanitasi.
- **PrivacyManager**: sanitasi deterministik, deteksi residual Local AI, dan keputusan privacy gate fail-closed.
- **Human Disposition Auto-Reconcile & Auto-FP**: mesin rekonsiliasi penutupan otomatis tiket Jira (`False Incident → Done`) dan alert SIEM yang terintegrasi penuh pada profil `FULL_AUTOMATION`, termasuk ketika field Analysis Result kosong.

## Persistent state

```text
<root>/
├── current -> releases/v5.33.2
├── releases/v5.33.2/
├── manager/
├── shared/
│   ├── control/
│   ├── playbooks/
│   ├── logs/
│   ├── audit_logs/
│   ├── workers/
│   └── backups/
├── .venv/
└── .installation-root
```

`current` dipindahkan secara atomik. `.installation-root` memastikan launcher menemukan root instalasi aktual. Persistent state tidak pernah disertakan ke dalam paket installer publik.

## Batas kepercayaan (trust boundaries)

1. Bukti mentah SIEM tetap berada di penyimpanan lokal terbatas.
2. Sanitasi deterministik berjalan sebelum evaluasi Playbook maupun pemanggilan AI eksternal.
3. Local AI mendeteksi residual sensitif tambahan secara lokal.
4. Privacy gate memblokir payload bila masih terdapat residual sensitif.
5. Playbook Engine dan Gemini hanya menerima `safe_payload` yang telah lulus privacy gate.
6. Seluruh output melewati `sanitize_ai_output()` dan `_classify_fp_decision()` sebelum mutasi Jira/SIEM atau pengiriman Telegram.
