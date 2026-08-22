# Troubleshooting

## TUI does not start

Check `.venv/bin/python`, `manager/soc_control_tui.py`, `current/VERSION`, `.installation-root`, launcher permissions, and interactive terminal availability.

## `cbreak()` / `nocbreak()` errors

Curses has no TTY. Do not use pipes, redirection, command substitution, or non-interactive subprocesses. Launch `manager/soc-tui` directly.

## Tickets are not processed

Check JQL, effective `jira_polling`, worker role, locks, Jira status, circuit breaker, last poll, and logs.

## Waiting without AI

Check profile, SIEM effective state, privacy gate, Local AI/Gemini availability, and manual-review reason.

## Package rejected

Check application identity, package type, version, minimum version, manifest file list, checksum, and compile gates.

## Checksum mismatch

Do not install. Confirm that ZIP and checksum are a matching pair and the file was not renamed after checksum generation.
