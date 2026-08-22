## Final fresh-install acceptance — default dan custom root

Full Installer berbasis runtime v5.27.0 dan Manager/TUI v1.27.11 telah diuji pada WSL Ubuntu 26.04 LTS.

Jalur root default berhasil:

```bash
python3 install.py
~/SOC-Automation/manager/soc-tui
```

Jalur custom root juga berhasil tanpa argumen tambahan saat launcher dijalankan:

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

Hasil membuktikan bahwa installer membuat virtual environment, release aktif, Manager/TUI, metadata `.installation-root`, dan launcher root-aware secara benar pada kedua jalur instalasi.
