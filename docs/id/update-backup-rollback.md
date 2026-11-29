# Update, Backup, dan Rollback

## Update (Online Supervised & Offline Stopped-Safe — v5.33.2)

`deploy_manager.py` dan `socctl.py deploy` mendukung dua mode aman secara otomatis: **Online Mode** (ketika `SocMaster` berjalan dan `in_flight == 0`: backup `0600` → `dry_run` → `apply` + `py_compile` → graceful worker restart → runtime health check) serta **Offline / Stopped-Safe Mode** (ketika `SocMaster` dan seluruh worker berhenti bersih: backup `0600` → `dry_run` → `apply` + `py_compile` → peralihan atomik `current` → validasi `py_compile` offline tanpa menyalakan layanan paksa, lengkap dengan rollback offline otomatis bila validasi gagal; menolak fail-closed bila masih ada worker orphan atau `in_flight > 0`).

Preflight → readiness → backup verification → package inspect → checksum → dry-run → stop jika diwajibkan → transactional staging → syntax/import/test gates → atomic current switch → start → post-update verification.

## Backup

Verifier membaca archive tanpa extraction, menghitung SHA-256, dan menolak absolute path, `..`, symlink, hardlink, device, atau member berbahaya.

## Rollback

Pilih previous atau target version. Release manager memasang shared links, menjalankan checks, dan mengganti current atomik. Restart komponen yang diminta manifest.

## Migration

Setiap release harus mendokumentasikan minimum version, schema change, compatibility, data migration, service restart, known issues, dan rollback target.

## Transisi Lintas-Epoch (`5.33.x` → `0.x.y` / `1.0.0`)

Mulai `v0.0.1` (`Gemini · Antigravity Edition`), `RELEASE.json` dan `manifest.json` menggunakan `"epoch": 2` (generasi `4.x`/`5.x` diklasifikasikan sebagai `epoch: 1`). `local_release_manager.py` dan `deploy_manager.py` mengevaluasi urutan `(epoch, major, minor, patch)` sehingga instalasi `5.33.3` dapat di-*upgrade* secara atomik ke `0.0.1` (dan seterusnya menuju `1.0.0`) tanpa `--force`, sekaligus mendukung *rollback* kembali ke `5.33.3` baik pada direktori `releases/v5.33.3` maupun `releases/5.33.3`.
