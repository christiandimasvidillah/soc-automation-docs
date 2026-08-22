# Operasi Harian

## Startup

1. Buka TUI dan periksa versi.
2. Jalankan preflight/readiness.
3. Pilih action modes aman.
4. Start ALL.
5. Verifikasi SocMaster, active worker, standby worker, service, AI status, dan feature profile.
6. Periksa first poll dan operational alerts.

## Monitoring

Queue, oldest ticket, lock age, last poll, circuit breaker, provider failures, disk, database integrity, logs, audit, history, dan retention.

## Perubahan mode

Gunakan TUI. Jangan mengedit state file manual kecuali recovery darurat. Tinjau effective state dan audit setelah satu cycle.

## Shutdown

Graceful Stop ALL mengubah action engines ke aman, menghentikan services, drain runtime, memverifikasi PID/state, dan menulis maintenance audit.
