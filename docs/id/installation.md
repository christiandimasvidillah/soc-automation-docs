# Instalasi Lengkap

## Platform yang diuji

- WSL 2
- Ubuntu 26.04 LTS
- Python 3 dengan `venv`
- User non-root

## 1. Unduh dan verifikasi

Unduh ZIP dan checksum dari release resmi. Nama yang direkomendasikan:

```text
SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip.sha256
```

Verifikasi:

```bash
sha256sum -c SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip.sha256
unzip -t SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
```

Jika checksum atau ZIP integrity gagal, jangan lanjutkan.

## 2. Instalasi root default

```bash
unzip SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
cd SOC-Automation-v5.27.0-FULL-INSTALL-r2
python3 install.py
~/SOC-Automation/manager/soc-tui
```

## 3. Instalasi custom root

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

Launcher menentukan root dalam urutan: explicit `--root`, `SOC_AUTOMATION_ROOT`, `.installation-root`, lalu lokasi launcher.

## 4. Apa yang dilakukan installer

1. Membuat `releases`, `manager`, `shared`, dan subdirectory operasional.
2. Menyalin runtime ke release versioned.
3. Menyalin Manager/TUI ke control plane.
4. Membuat `current` symlink secara atomik.
5. Menulis `.installation-root` dengan permission terbatas.
6. Membuat virtual environment.
7. Memasang requirements.
8. Menampilkan root dan launcher final.

## 5. Konfigurasi dan commissioning

- Buat konfigurasi lokal dari `env.example`.
- Jangan menyalin credential produksi ke repository atau screenshot.
- Jalankan configuration preflight.
- Verifikasi Local AI, Gemini, Telegram, Jira, dan SIEM sesuai sandbox.
- Mulai action engine pada `SHADOW` atau `DISABLED`.
- Uji benign case, blocker case, privacy failure, dan partial-state recovery.

## Catatan curses

Jalankan TUI langsung pada terminal interaktif. Pipe atau redirect dapat menghasilkan `cbreak()`/`nocbreak()` error walaupun instalasi valid.
