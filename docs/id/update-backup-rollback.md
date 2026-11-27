# Update, Backup & Rollback

## Full Installer vs paket patch

- **Full Installer (`SOC-Automation-v5.33.2-FULL-INSTALL.zip`)**: digunakan untuk instalasi baru pada root default maupun custom root.
- **Incremental Runtime Patch (`soc-automation-patch-v5.33.2.zip`)**: memperbarui rilis runtime yang sudah terpasang secara transaksional melalui TUI / `deploy_manager.py`.
- **Manager/TUI Update (`soc-automation-manager-tui-v1.32.2.zip`)**: memperbarui control plane TUI, `socctl.py`, `soc_master.py`, dan `standby_worker.py` secara atomik dengan backup otomatis.

## Mode Online Supervised & Offline Stopped-Safe (v5.33.2)

`deploy_manager.py` dan `socctl.py deploy` secara otomatis mendeteksi apakah layanan sedang menyala (**Online Mode**: memverifikasi `in_flight == 0`, membuat backup `0600`, menerapkan rilis, dan menjalankan graceful worker restart) atau berhenti bersih (**Offline / Stopped-Safe Mode**: membuat backup `0600`, menjalankan `dry_run`, menerapkan rilis beserta `py_compile`, mengalihkan symlink `current` secara atomik, dan memvalidasi `py_compile` offline tanpa memicu kegagalan maupun menyalakan layanan secara paksa; menolak fail-closed apabila masih ada worker orphan atau `in_flight > 0`).

## Alur upgrade runtime transaksional

```text
verifikasi SHA-256
→ pemeriksaan maintenance readiness (in_flight = 0)
→ backup arsip terverifikasi
→ dry-run validasi manifest dan kompilasi
→ penerapan atomik dan pengalihan symlink current
→ verifikasi kesehatan worker pasca-update
→ rollback otomatis bila validasi gagal
```

## Backup dan rollback

Selalu buat dan verifikasi backup state sebelum perubahan versi. Arsip backup disimpan dengan izin terbatas (`0600`) di luar jalur distribusi publik dan mendukung pengembalian symlink `current` secara atomik kapan saja diperlukan.
