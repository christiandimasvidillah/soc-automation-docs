# Update, Backup, and Rollback

## Online Supervised & Offline Stopped-Safe Modes (v5.33.2)

`deploy_manager.py` and `socctl.py deploy` automatically select between **Online Mode** (when `SocMaster` is running and `in_flight == 0`: `0600` pre-deploy backup → `dry_run` → `apply` + `py_compile` → graceful worker restart → runtime health validation) and **Offline / Stopped-Safe Mode** (when `SocMaster` and all workers are cleanly stopped: `0600` pre-deploy backup → `dry_run` → `apply` + `py_compile` → atomic `current` switch → offline `py_compile` validation without starting services, with automatic offline rollback on failure; fails closed if orphan workers or `in_flight > 0` are detected).

The safe workflow is preflight, readiness, verified backup, inspect, checksum, dry-run, required stop, transactional staging, syntax/import/tests, atomic current switch, start, and post-update verification. Backups are read without extraction and unsafe members are rejected. Rollback validates a previous release and shared links, then switches atomically. Every release documents minimum version, schema/migration, compatibility, restart, known issues, and rollback target.

## Cross-Epoch Transition (`5.33.x` → `0.x.y` / `1.0.0`)

Starting with `v0.0.1` (`Gemini · Antigravity Edition`), `RELEASE.json` and `manifest.json` carry `"epoch": 2` (legacy `4.x`/`5.x` lines map to `epoch: 1`). `local_release_manager.py` and `deploy_manager.py` compare `(epoch, major, minor, patch)`, enabling seamless atomic upgrades from `5.33.3` to `0.0.1` (and onward to `1.0.0`) without `--force`, while preserving verified rollback to `5.33.3` across both `releases/v5.33.3` and `releases/5.33.3` directory layouts.
