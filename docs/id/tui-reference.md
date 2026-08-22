# Referensi TUI

## Navigasi umum

Gunakan panah untuk memilih, Enter untuk membuka, dan tombol kembali sesuai footer. TUI harus dijalankan langsung pada terminal interaktif.

## Dashboard

Menampilkan runtime/TUI version, active slot, master, workers, health, service, feature profile, AI provider/model, viewer, database, dan live ticket.

## Runtime Control

- Live ticket processing
- Ghost-ticket reconciliation
- Ticket observability dan history
- Worker restart
- Start ALL
- Graceful Stop runtime
- Graceful Stop ALL

## Update Manager

- Inspect package dan manifest
- Verify checksum
- Maintenance readiness
- Dry-run
- Transactional runtime apply
- Manager/TUI update
- Deployment status
- Rollback previous/target

## Diagnostics

Configuration preflight, privacy regression, Local AI schema/model, runtime health, backup verification, release qualification, action engine diagnostics, dan filesystem checks.

## Maintenance

Retention, cleanup, allowlist, ticket reprocess, live reconciliation, secret scan, Safe Full Installer build, installer ZIP scan, compile, dan test utilities.

## Panduan interpretasi

- `HEALTHY/RUNNING/ACTIVE`: terbukti sehat.
- `READY/STANDBY/SHADOW`: tersedia tetapi bukan full action.
- `FAILED/DEAD/STOPPED`: membutuhkan tindakan.
- `UNKNOWN`: data tidak cukup; bukan kondisi sehat.
