# Manager/TUI v1.27.9 — Custom Root Launcher & Installer Portability Fix

**Status:** Latest Manager/TUI hotfix  
**Runtime compatibility:** v5.27.0 or newer

## Previous issue

The `manager/soc-tui` launcher used the fixed root `~/SOC-Automation`, causing custom-root installations to search for the virtual environment under the default root.

## Changes

- Root-aware launcher.
- Explicit `--root` support.
- `SOC_AUTOMATION_ROOT` support.
- `.installation-root` metadata.
- Root discovery from the launcher location.
- Error messages include the effective root.
- Shared-directory initialization.
- Updated Safe Full Installer Builder.
- Updated Indonesian and English documentation.
- Custom-root acceptance coverage.

## Runtime impact

No changes to Jira, SIEM, the privacy pipeline, Local AI, Gemini, Telegram, Auto-FP, ticket processing, or databases.

## Restart requirement

Exit and reopen the TUI after applying the update.
