# Addition — Custom Installation Root

## Custom-root support

Starting with **Manager/TUI v1.27.9**, the Full Installer consistently supports installation roots other than `~/SOC-Automation`.

Example:

```bash
python3 install.py --root ~/SOC-Automation-Test
```

The installer persists the effective root in:

```text
~/SOC-Automation-Test/.installation-root
```

The launcher can then be executed directly:

```bash
~/SOC-Automation-Test/manager/soc-tui
```

## Root-resolution order

1. Explicit `--root` argument.
2. `SOC_AUTOMATION_ROOT` environment variable.
3. `.installation-root` metadata.
4. Parent directory of `manager/soc-tui`.

## Directories initialized by the installer

```text
<root>/shared/logs
<root>/shared/control
<root>/shared/audit_logs
<root>/shared/workers
<root>/shared/backups
```
