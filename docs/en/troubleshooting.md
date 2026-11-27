# Troubleshooting

## TUI does not start

Check `.venv/bin/python`, `manager/soc_control_tui.py`, `current/VERSION`, `.installation-root`, launcher permissions, and interactive terminal availability.

## `cbreak()` / `nocbreak()` errors

Curses has no TTY. Do not use pipes, redirection, command substitution, or non-interactive subprocesses. Launch `manager/soc-tui` directly.

## Tickets are not processed

Check JQL, effective `jira_polling`, worker role, locks, Jira status, circuit breaker, last poll, and logs.

## Waiting without AI

Check profile, SIEM effective state, privacy gate, Local AI/Gemini availability, and manual-review reason.

## Gemini `401` / `429` / `503` or key rotation

Run `python3 manager/socctl.py gemini status` and `python3 manager/socctl.py gemini probe --generate` (or open **`[6] Diagnostics` → `Gemini API key & live model probe`**) to inspect the active 12-hex `key_fingerprint`, `shared/.env` `0600` permissions, live `models.list()` availability, and per-model readiness (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`) without reading or printing the API key. Starting in v5.33.1, the probe allocates `max_output_tokens=1024` and minimal `thinking_config` for reasoning models so healthy endpoints report `READY` rather than `EMPTY_RESPONSE`. Rotate expired or rate-limited keys safely with `socctl.py gemini set-key --verify --restart-workers`.

## Package rejected

Check application identity, package type, version, minimum version, manifest file list, checksum, and compile gates.

## Checksum mismatch

Do not install. Confirm that ZIP and checksum are a matching pair and the file was not renamed after checksum generation.
