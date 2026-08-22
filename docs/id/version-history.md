## Acceptance update — v1.27.11 pada root default

Fresh installation pada WSL Ubuntu 26.04 LTS berhasil memasang runtime v5.27.0 dan Manager/TUI v1.27.11 pada `~/SOC-Automation`.

Launcher berhasil membuka TUI melalui automatic root detection dan explicit `--root`. Error curses sebelumnya dikonfirmasi berasal dari execution context non-interaktif, bukan defect root-aware launcher.

Status Full Installer revision baru tetap **pending** sampai pengujian custom root selesai.
