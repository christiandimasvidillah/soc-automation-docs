# Instalasi Lengkap

## Platform yang diuji

- Linux / WSL 2 (Ubuntu LTS)
- Python 3 dengan dukungan `venv`
- Akun pengguna non-root

## 1. Unduh dan verifikasi

Unduh paket Full Installer dan file checksum dari rilis resmi:

```text
SOC-Automation-v5.32.0-FULL-INSTALL.zip
SOC-Automation-v5.32.0-FULL-INSTALL.zip.sha256
```

Verifikasi integritas sebelum ekstraksi:

```bash
sha256sum -c SOC-Automation-v5.32.0-FULL-INSTALL.zip.sha256
unzip -t SOC-Automation-v5.32.0-FULL-INSTALL.zip
```

Jika checksum atau integritas ZIP gagal, hentikan proses instalasi.

## 2. Instalasi root default

```bash
unzip SOC-Automation-v5.32.0-FULL-INSTALL.zip
cd SOC-Automation-v5.32.0-FULL-INSTALL
python3 install.py
~/SOC-Automation/manager/soc-tui
```

## 3. Instalasi custom root

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

Launcher menentukan root secara berurutan: argumen eksplisit `--root`, `SOC_AUTOMATION_ROOT`, metadata `.installation-root`, lalu lokasi launcher.

## 4. Apa yang dilakukan installer

1. Membuat direktori `releases`, `manager`, `shared`, dan subdirektori operasional.
2. Menyalin kode runtime ke direktori rilis berversi (`releases/v5.32.0`).
3. Menyalin Manager/TUI v1.31.0 ke control plane `manager/`.
4. Membuat symlink `current` secara atomik.
5. Menulis `.installation-root` dengan izin `0600`.
6. Membuat virtual environment `.venv` dan memasang dependensi `requirements.txt`.
7. Menampilkan lokasi root efektif dan perintah peluncuran TUI.

## 5. Konfigurasi dan commissioning

- Buat `shared/.env` lokal dari template `config/env.example` dengan izin `0600`.
- Jangan menyalin kredensial produksi ke repositori atau tangkapan layar.
- Jalankan *Configuration Preflight* melalui TUI Diagnostics.
- Verifikasi konektivitas Local AI, Gemini, Telegram, Jira, dan SIEM sesuai lingkungan uji.
- Flag `playbook_engine` secara bawaan bernilai `OFF` hingga aturan Playbook ditinjau dan disetujui operator.

## Catatan terminal interaktif

Jalankan `soc-tui` langsung pada terminal interaktif (TTY). Penggunaan pipe atau redirect dapat memicu error `cbreak()`/`nocbreak()` meskipun instalasi valid.
