# Complete Installation

## Tested platform

- WSL 2
- Ubuntu 26.04 LTS
- Python 3 with `venv`
- Non-root user

## 1. Download and verify

Recommended assets:

```text
SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip.sha256
```

Verify:

```bash
sha256sum -c SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip.sha256
unzip -t SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
```

Do not continue if checksum or ZIP integrity fails.

## 2. Default-root installation

```bash
unzip SOC-Automation-v5.27.0-FULL-INSTALL-r2.zip
cd SOC-Automation-v5.27.0-FULL-INSTALL-r2
python3 install.py
~/SOC-Automation/manager/soc-tui
```

## 3. Custom-root installation

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

The launcher resolves roots in this order: explicit `--root`, `SOC_AUTOMATION_ROOT`, `.installation-root`, then launcher location.

## 4. Installer behavior

1. Create `releases`, `manager`, `shared`, and operational subdirectories.
2. Copy runtime into a versioned release.
3. Copy Manager/TUI into the control plane.
4. Create `current` atomically.
5. Write `.installation-root` with restricted permissions.
6. Create the virtual environment.
7. Install requirements.
8. Display the final root and launcher.

## 5. Configuration and commissioning

Create local configuration from `env.example`, run preflight, validate providers against sandboxes, start action engines in `SHADOW` or `DISABLED`, and test benign, blocker, privacy-failure, and partial-state cases.

## Curses note

Launch the TUI directly in an interactive terminal. Pipes or redirection may produce `cbreak()`/`nocbreak()` errors even when the installation is valid.
