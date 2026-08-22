## TUI reports `cbreak() returned ERR`

The following message indicates that curses does not have a valid interactive terminal:

```text
_curses.error: cbreak() returned ERR
_curses.error: nocbreak() returned ERR
```

Avoid launching the TUI with patterns such as:

```bash
soc-tui | tee output.log
soc-tui > output.log
OUTPUT="$(soc-tui)"
```

Launch it directly:

```bash
~/SOC-Automation/manager/soc-tui
```

Use an explicit root when required:

```bash
~/SOC-Automation/manager/soc-tui --root "$HOME/SOC-Automation"
```

Terminal checks:

```bash
test -t 0 && echo "stdin TTY PASS"
test -t 1 && echo "stdout TTY PASS"
printf 'TERM=<%s>\n' "${TERM-UNSET}"
```
