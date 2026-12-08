# Full Automation Installation (Linux/WSL & Windows Native Launcher)

## Linux / WSL Installation & Cross-Epoch Upgrade
Use the portable installer `SOC-Automation-v1.0.8-FULL-INSTALL.zip` (`python3 install.py --root ~/SOC-Automation`) and configure `shared/.env` (`0600`) via TUI Hub `[3]` (*All-in-One Config Center*). For cross-epoch upgrades from `v5.33.3` (`epoch: 1`), apply `soc-automation-patch-v1.0.8.zip` and `soc-automation-manager-tui-v1.0.8.zip` after verifying `SHA256SUMS`.

## Windows Native Launcher (`v1.0.8`)
On Windows + WSL2 hosts, run the local shortcut generator from Windows PowerShell to install double-click Desktop & Start Menu `.lnk` shortcuts (`wt.exe -> wsl.exe -> soc-tui`) with a custom Antigravity icon:

```powershell
powershell.exe -ExecutionPolicy Bypass -File scripts\install_windows_launcher.ps1 -SocRoot "~/SOC-Automation"
```

Prepare WSL/Linux, a non-root service user, Python venv/pip, tmux, systemd user services, network access to configured providers, Local AI when enabled, and sufficient persistent disk. Create releases/current/manager/shared/.venv structure; keep persistent state under shared. Install requirements in the virtual environment, create shared/.env with 0600 permission, install optional user services, run configuration/health/privacy/readiness preflights, then Start All through the TUI in safe SHADOW modes. Accept only one active worker, healthy SQLite, passing privacy tests, and localhost-only viewers.

<!-- custom-root-launcher-v1.27.9 -->
## Custom root and root-aware launcher

Starting with Manager/TUI v1.27.9, installations created with `python3 install.py --root <path>` persist the effective root in `.installation-root`. The `manager/soc-tui` launcher resolves the root from `--root`, `SOC_AUTOMATION_ROOT`, installation metadata, or its own location.

<!-- cumulative-installer-generation-v1.27.10 -->
## Manager/TUI v1.27.10 - Custom-root installation

Cumulative patch v1.27.10 can be installed directly from v1.27.8 or v1.27.9. The installer uses `chr(10)` for root metadata and validates generated `install.py` before distribution.

> **Windows System Tray & WSL Keep-Alive (`v1.0.8`):** By default, `install_windows_launcher.ps1` installs a lightweight **System Tray Controller** (`soc-tray.ps1`) that keeps the WSL2 session alive so closing the terminal window with **`X`** does not terminate active SOC Automation workers. Right-click the tray icon to **Open TUI**, **Open Web SIEM Console**, **Start Automation Stack**, **Check Live Status**, or **Stop Automation & Exit Tray (Graceful ALL)**. Pass `-NoTray` for a direct `wt.exe` shortcut.
