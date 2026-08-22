# Addition — Launcher searches for `.venv` under the wrong root

## Symptom

```text
ERROR: Python virtual environment was not found:
/home/user/SOC-Automation/.venv/bin/python
```

The installation actually exists under a custom root.

## Resolution

1. Confirm that Manager/TUI v1.27.9 or newer is installed.
2. Verify the metadata:

```bash
cat <root>/.installation-root
```

3. Run the launcher from the installation root:

```bash
<root>/manager/soc-tui
```

4. When required, use an explicit override:

```bash
<root>/manager/soc-tui --root <root>
```

or:

```bash
SOC_AUTOMATION_ROOT=<root> <root>/manager/soc-tui
```
