# Tambahan — Launcher mencari `.venv` pada lokasi salah

## Gejala

```text
ERROR: Python virtual environment tidak ditemukan:
/home/user/SOC-Automation/.venv/bin/python
```

Padahal instalasi berada pada custom root.

## Penyelesaian

1. Pastikan Manager/TUI minimal v1.27.9.
2. Periksa metadata:

```bash
cat <root>/.installation-root
```

3. Jalankan launcher dari root instalasi:

```bash
<root>/manager/soc-tui
```

4. Jika diperlukan, gunakan override eksplisit:

```bash
<root>/manager/soc-tui --root <root>
```

atau:

```bash
SOC_AUTOMATION_ROOT=<root> <root>/manager/soc-tui
```
