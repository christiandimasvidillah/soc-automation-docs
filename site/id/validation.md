# Tambahan — Acceptance test custom root

Release dinyatakan lulus bila seluruh pengujian berikut PASS:

- Default installation root.
- Custom installation root.
- Root discovery dari lokasi launcher.
- Root discovery dari `.installation-root`.
- `SOC_AUTOMATION_ROOT` override.
- Explicit `--root` override.
- Launcher menemukan `.venv/bin/python`.
- Launcher menemukan `current/VERSION`.
- Pesan kegagalan menampilkan effective root dan expected path.
- Python compilation, manifest, checksum, dan ZIP integrity.
