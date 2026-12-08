# SOC Automation v1.0.8 — Catatan Rilis (Gemini · Antigravity Edition)

**Tanggal Rilis:** 2026-12-09 · **Epoch:** 2 · **Tahap:** GA Patch

## Pembaruan Utama
1. **Unified Stack Control (`socctl.py stack` & TUI Hub 2)**
   - Menambahkan `soc_automation/stack_control.py` dan sub-perintah `socctl.py stack {status,start-all,stop-all,restart-all,enable-all,disable-all,sync-units,service}` sebagai pusat kendali tunggal seluruh unit `systemd --user` (`soc-master`, `soc-viewer`, `soc-playbook-miner`, `soc-human-disposition-reconcile`, serta pemantauan unit opsional/legacy).
   - Menambahkan submenu **Unified Stack Control** di bagian teratas TUI **Hub 2: Service & Operating Mode Control**, mencakup 1-klik **Off-Shift Shutdown (Graceful Stop ALL + Disable Auto-Start)**, kontrol per-layanan, serta tampilan langsung status `Linger` dan PID WSL2 keep-alive.
2. **Dukungan Systemd Native untuk SocMaster & Web SIEM Console**
   - Memperbarui `start_all_services.py`, `graceful_stop_all.py`, `socctl.py dashboard stop`, dan `service_status.py` agar mengelola `soc-master.service` dan `soc-viewer.service` secara native di bawah `systemd --user` (tetap mendukung *fallback* `tmux` otomatis) serta menampilkan status auto-start (`enabled`/`disabled`).
3. **Penyempurnaan Windows System Tray & WSL2 Keep-Alive (`install_windows_launcher.ps1`)**
   - Memperbaiki kegagalan keep-alive `code=-1` (`WSL_E_DISTRO_NOT_FOUND`) dengan `--exec /usr/bin/sleep infinity`, melepas pengalihan stdin pada proses keep-alive, menambahkan *auto-fallback* distro default, serta pencatatan diagnostik ke `%LOCALAPPDATA%\SOCAutomation\tray.log`.
   - Menghubungkan menu tray **Start Automation Stack** dan **Graceful ALL** ke `socctl.py stack`, serta menambahkan menu **Off-Shift Stop & Disable Auto-Start (Exit Tray)**.
