# Tambahan — Custom Installation Root

## Dukungan root kustom

Mulai **Manager/TUI v1.27.9**, Full Installer mendukung root instalasi selain `~/SOC-Automation` secara konsisten.

Contoh:

```bash
python3 install.py --root ~/SOC-Automation-Test
```

Installer akan menyimpan root efektif ke:

```text
~/SOC-Automation-Test/.installation-root
```

Launcher dapat dijalankan langsung:

```bash
~/SOC-Automation-Test/manager/soc-tui
```

## Urutan penentuan root

1. Argumen eksplisit `--root`.
2. Environment variable `SOC_AUTOMATION_ROOT`.
3. Metadata `.installation-root`.
4. Parent directory dari lokasi `manager/soc-tui`.

## Direktori yang dibuat installer

```text
<root>/shared/logs
<root>/shared/control
<root>/shared/audit_logs
<root>/shared/workers
<root>/shared/backups
```
