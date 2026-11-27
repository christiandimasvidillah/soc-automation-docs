# Update, Backup & Rollback

## Full Installer versus patch packages

- **Full Installer (`SOC-Automation-v5.33.1-FULL-INSTALL.zip`)**: designed for fresh installations on default or custom roots.
- **Incremental Runtime Patch (`soc-automation-patch-v5.33.1.zip`)**: upgrades existing runtime installations transactionally via TUI or `deploy_manager.py`.
- **Manager/TUI Update (`soc-automation-manager-tui-v1.32.1.zip`)**: atomically updates `soc_control_tui.py`, `socctl.py`, `soc_master.py`, and `standby_worker.py` with automatic backup creation.

## Transactional runtime upgrade flow

```text
SHA-256 verification
→ maintenance readiness check (in_flight = 0)
→ verified pre-update backup archive
→ manifest and compilation dry-run
→ atomic release staging and current symlink switch
→ post-update worker health verification
→ automatic rollback on failure
```

## Backup and rollback

Always create and verify state backups prior to upgrades. Backups are stored locally with restricted `0600` permissions outside public distribution artifacts and support atomic `current` symlink rollback whenever needed.
