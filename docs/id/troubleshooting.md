# Troubleshooting

## TUI tidak terbuka

Periksa `.venv/bin/python`, `manager/soc_control_tui.py`, `current/VERSION`, `.installation-root`, permission launcher, dan terminal interaktif.

## `cbreak()` / `nocbreak()` error

Curses tidak memiliki TTY. Jangan gunakan pipe, redirect, command substitution, atau subprocess non-interaktif. Jalankan `manager/soc-tui` langsung.

## Tiket tidak diproses

Periksa JQL, effective `jira_polling`, worker role, lock, Jira status, circuit breaker, last poll, dan logs.

## Waiting tanpa AI

Periksa profile, SIEM effective state, privacy gate, Local AI/Gemini availability, dan manual-review reason.

## Package ditolak

Periksa application identity, package type, version, minimum version, manifest file list, checksum, dan compile gates.

## Checksum mismatch

Jangan install. Pastikan ZIP dan `.sha256` merupakan pasangan yang sama dan file tidak di-rename setelah checksum dibuat.
