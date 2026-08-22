## Fresh-install acceptance — root default

Status acceptance root default:

```text
Download/distribution path : PASS
Installer execution        : PASS
Runtime copied             : PASS
Manager copied             : PASS
Virtual environment        : PASS
Current symlink            : PASS
Automatic root detection   : PASS
Explicit root override     : PASS
TUI startup                : PASS
```

Pesan `_curses.error: cbreak() returned ERR` yang muncul saat TUI dijalankan melalui pipe atau subprocess non-interaktif tidak diklasifikasikan sebagai kegagalan launcher. Acceptance TUI harus dilakukan langsung pada terminal dengan `stdin` dan `stdout` berupa TTY.

Custom-root acceptance tetap wajib diselesaikan sebelum Full Installer revision baru dipromosikan sebagai Latest.
