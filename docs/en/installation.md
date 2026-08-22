## Fresh-install acceptance for v5.27.0 + Manager/TUI v1.27.11

Fresh-install testing was performed on WSL Ubuntu 26.04 LTS using a Full Installer built after applying Manager/TUI v1.27.11.

Default-root results:

```text
Installation root          : ~/SOC-Automation
Installer execution        : PASS
Runtime installation       : PASS
Virtual environment        : PASS
Manager/TUI installation   : PASS
Automatic root detection   : PASS
Explicit --root            : PASS
Interactive curses startup : PASS
```

The following command opened the TUI successfully:

```bash
~/SOC-Automation/manager/soc-tui
```

The explicit-root command also succeeded:

```bash
~/SOC-Automation/manager/soc-tui \
  --root "$HOME/SOC-Automation"
```

Curses applications must be launched directly from an interactive terminal. Do not test the TUI through pipes, output redirection, command substitution, or a subprocess without a pseudo-terminal.
