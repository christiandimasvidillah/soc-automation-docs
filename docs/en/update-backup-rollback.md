# Update, Backup & Rollback

## Full Installer versus patches

Full Installer is for new installations; incremental patches upgrade existing runtime through TUI; Manager/TUI patches update the control plane without reinstalling runtime.

## Manager/TUI upgrade

v1.27.11 is cumulative from v1.27.8, v1.27.9, and v1.27.10.

## Incremental runtime update

```text
checksum
→ readiness
→ inspect manifest/minimum version
→ dry-run
→ transactional apply
→ post-update verification
→ rollback on failure
```

## Backup and rollback

Back up persistent shared state, verify readability/checksum/version/encryption/retention, never publish backups, and use atomic `current` switching with post-rollback verification and audit.
