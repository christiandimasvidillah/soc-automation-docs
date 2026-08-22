# Known Issues

## Public edition

Endpoint, identity, allowlist, thresholds, dan konfigurasi environment-specific tidak ditampilkan. Gunakan runbook internal untuk detail produksi.

## Full Installer

Untuk instalasi baru, bukan menu incremental Update Manager.

## Curses

TUI memerlukan terminal interaktif. Pipe/redirect dapat menghasilkan `cbreak()` error walaupun instalasi valid.

## Superseded internal builds

- v1.27.9: generated installer newline defect.
- v1.27.10: non-interactive launcher validation inherited production environment.
- v1.27.11: cumulative recommended Manager/TUI update.

## AI availability

Configured ON dapat menjadi effective BLOCKED. Selalu gunakan effective state dan fail-closed behavior.
