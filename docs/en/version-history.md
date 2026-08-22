## Acceptance update — v1.27.11 on the default root

A fresh installation on WSL Ubuntu 26.04 LTS successfully installed runtime v5.27.0 and Manager/TUI v1.27.11 under `~/SOC-Automation`.

The launcher opened the TUI successfully through both automatic root detection and explicit `--root`. The earlier curses error was confirmed to be caused by a non-interactive execution context rather than a root-aware launcher defect.

The new Full Installer revision remains **pending** until custom-root testing is complete.
