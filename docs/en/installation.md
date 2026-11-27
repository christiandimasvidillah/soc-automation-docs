# Complete Installation

## Tested platform

- Linux / WSL 2 (Ubuntu LTS)
- Python 3 with `venv`
- Non-root user account

## 1. Download and verify

Download the Full Installer archive and checksum from the official release:

```text
SOC-Automation-v5.33.1-FULL-INSTALL.zip
SOC-Automation-v5.33.1-FULL-INSTALL.zip.sha256
```

Verify integrity before extraction:

```bash
sha256sum -c SOC-Automation-v5.33.1-FULL-INSTALL.zip.sha256
unzip -t SOC-Automation-v5.33.1-FULL-INSTALL.zip
```

Do not continue if checksum verification or ZIP integrity fails.

## 2. Default-root installation

```bash
unzip SOC-Automation-v5.33.1-FULL-INSTALL.zip
cd SOC-Automation-v5.33.1-FULL-INSTALL
python3 install.py
~/SOC-Automation/manager/soc-tui
```

## 3. Custom-root installation

```bash
python3 install.py --root "$HOME/SOC-Automation-Custom-Test"
~/SOC-Automation-Custom-Test/manager/soc-tui
```

The root-aware launcher resolves the installation root in order: explicit `--root`, `SOC_AUTOMATION_ROOT`, `.installation-root`, and launcher directory.

## 4. What the installer performs

1. Creates `releases`, `manager`, `shared`, and operational subdirectories.
2. Copies runtime files into the versioned directory (`releases/v5.33.1`).
3. Copies Manager/TUI v1.32.1 into `manager/`.
4. Atomically points the `current` symlink at the installed release.
5. Writes `.installation-root` with `0600` permissions.
6. Creates `.venv` and installs `requirements.txt` dependencies.
7. Prints the effective installation root and launcher path.

## 5. Configuration and commissioning

- Create a local `shared/.env` from `config/env.example` with `0600` permissions.
- Never commit production credentials to repositories or screenshots.
- Run *Configuration Preflight* from TUI Diagnostics.
- Verify Local AI, Gemini, Telegram, Jira, and SIEM connectivity in your test sandbox.
- Keep `playbook_engine` in its default `OFF` state until rules are reviewed and explicitly approved.

## Interactive terminal note

Launch `soc-tui` directly in an interactive TTY terminal. Pipes or output redirection can trigger `cbreak()`/`nocbreak()` errors even on a valid installation.
