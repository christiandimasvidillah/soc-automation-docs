# Update, Backup & Rollback

## Full Installer vs incremental patch

- Full Installer: instalasi baru.
- Incremental patch: upgrade instalasi existing melalui TUI.
- Manager/TUI patch: update control plane tanpa reinstall runtime.

## Upgrade Manager/TUI

v1.27.11 cumulative mendukung direct upgrade dari v1.27.8, v1.27.9, atau v1.27.10.

## Incremental runtime update

```text
checksum
→ readiness
→ inspect manifest/minimum version
→ dry-run
→ transactional apply
→ post-update verification
→ rollback jika gagal
```

## Backup

Backup persistent shared state sebelum perubahan besar. Verifikasi readability, checksum, timestamp, version, encryption, dan retention. Jangan masukkan backup ke public release.

## Rollback

Pause action bila perlu, pilih previous/target release, switch `current` atomik, restart, verifikasi runtime/schema/config, lalu audit reason/outcome.
