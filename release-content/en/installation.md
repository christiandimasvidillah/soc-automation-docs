## Custom root and root-aware launcher

Starting with Manager/TUI v1.27.9, the installer persists the effective root in `.installation-root`. The launcher resolves the root from `--root`, `SOC_AUTOMATION_ROOT`, installation metadata, or its own location.
