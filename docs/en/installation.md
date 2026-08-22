## Final fresh-install acceptance — default and custom roots

The Full Installer based on runtime v5.27.0 and Manager/TUI v1.27.11 was tested on WSL Ubuntu 26.04 LTS.

The default-root path passed:

```bash
python3 install.py
~/SOC-Automation/manager/soc-tui
```

The custom-root path also passed without an additional argument when launching the installed TUI:

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

The results confirm that the installer correctly creates the virtual environment, active release, Manager/TUI, `.installation-root` metadata, and root-aware launcher for both installation paths.
