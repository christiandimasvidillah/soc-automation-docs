# Known Issues

## Public edition

Environment-specific endpoints, identities, allowlists, thresholds, and configuration are hidden. Use internal runbooks for production details.

## Full Installer

For new installations only; do not apply it through the incremental Update Manager.

## Curses

The TUI requires an interactive terminal. Pipes/redirection may produce `cbreak()` errors even when installation is valid.

## Superseded internal builds

v1.27.9 had a generated-installer newline defect; v1.27.10 inherited the production environment during non-interactive launcher validation; v1.27.11 is the recommended cumulative update.

## AI availability

Configured ON may become effective BLOCKED. Always use effective state and fail-closed behavior.
