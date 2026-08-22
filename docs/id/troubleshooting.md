## TUI menampilkan `cbreak() returned ERR`

Pesan berikut menunjukkan bahwa curses tidak memiliki terminal interaktif yang valid:

```text
_curses.error: cbreak() returned ERR
_curses.error: nocbreak() returned ERR
```

Hindari menjalankan TUI dengan pola berikut:

```bash
soc-tui | tee output.log
soc-tui > output.log
OUTPUT="$(soc-tui)"
```

Jalankan TUI langsung:

```bash
~/SOC-Automation/manager/soc-tui
```

Jika perlu menentukan root:

```bash
~/SOC-Automation/manager/soc-tui --root "$HOME/SOC-Automation"
```

Pemeriksaan terminal:

```bash
test -t 0 && echo "stdin TTY PASS"
test -t 1 && echo "stdout TTY PASS"
printf 'TERM=<%s>\n' "${TERM-UNSET}"
```
