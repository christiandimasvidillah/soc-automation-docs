## Fresh-install acceptance — default root

Default-root acceptance status:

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

A `_curses.error: cbreak() returned ERR` message produced when the TUI is launched through a pipe or non-interactive subprocess is not classified as a launcher failure. TUI acceptance must run directly in a terminal where `stdin` and `stdout` are TTYs.

Custom-root acceptance remains mandatory before promoting a new Full Installer revision to Latest.
