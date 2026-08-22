## Hasil fresh-install acceptance v5.27.0 + Manager/TUI v1.27.11

Pengujian fresh installation dilakukan pada WSL Ubuntu 26.04 LTS menggunakan package Full Installer yang dibangun setelah Manager/TUI v1.27.11 diterapkan.

Hasil pada root default:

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

Perintah berikut berhasil membuka TUI:

```bash
~/SOC-Automation/manager/soc-tui
```

Perintah dengan root eksplisit juga berhasil:

```bash
~/SOC-Automation/manager/soc-tui \
  --root "$HOME/SOC-Automation"
```

Aplikasi curses harus dijalankan langsung pada terminal interaktif. Jangan menguji TUI menggunakan pipe, output redirection, command substitution, atau subprocess tanpa pseudo-terminal.
