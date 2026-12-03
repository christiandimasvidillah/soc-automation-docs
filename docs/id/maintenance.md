# Update, Backup, Rollback, Maintenance

## Update aman
1. Configuration preflight dan maintenance readiness.
2. Pastikan in-flight nol dan deployment idle.
3. Verifikasi backup dan ruang disk.
4. Inspect ZIP, SHA-256, manifest, minimum version, files.
5. Dry-run.
6. Graceful Stop All bila perlu.
7. Transactional staging deploy, syntax/test gate, atomic current switch.
8. Start All dan post-update verification.

12. Gunakan **Storage Lifecycle Cleanup** (Hub `[7]` TUI atau `socctl.py lifecycle preview|apply --confirm`) untuk memangkas cadangan (`MAX_BACKUP_ARCHIVES=5`, `.before-*` > 7 hari), memutar & mengompres log `.jsonl` (`0600` `.jsonl.gz`), serta menjalankan `PRAGMA incremental_vacuum` pada SQLite.

Backup verifier membaca gzip/tar tanpa extraction dan menolak absolute path, traversal, symlink, hardlink, serta device. Rollback memasang shared links, menjalankan checks, dan mengganti current secara atomik.
