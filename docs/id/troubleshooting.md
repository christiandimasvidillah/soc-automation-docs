# Troubleshooting

## TUI tidak terbuka

Periksa `.venv/bin/python`, `manager/soc_control_tui.py`, `current/VERSION`, `.installation-root`, permission launcher, dan terminal interaktif.

## `cbreak()` / `nocbreak()` error

Curses tidak memiliki TTY. Jangan gunakan pipe, redirect, command substitution, atau subprocess non-interaktif. Jalankan `manager/soc-tui` langsung.

## Tiket tidak diproses

Periksa JQL, effective `jira_polling`, worker role, lock, Jira status, circuit breaker, last poll, dan logs.

## Waiting tanpa AI

Periksa profile, SIEM effective state, privacy gate, Local AI/Gemini availability, dan manual-review reason.

## Gemini `401` / `429` / `503` atau rotasi key

Jalankan `python3 manager/socctl.py gemini status` dan `python3 manager/socctl.py gemini probe --generate` (atau buka **`[6] Diagnostics` → `Gemini API key & live model probe`**) untuk memeriksa `key_fingerprint`, izin `0600` pada `shared/.env`, ketersediaan model akun, serta status per model (`READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, `AUTH_INVALID`) tanpa membaca atau mencetak API key. Mulai v5.33.1, probe mengalokasikan `max_output_tokens=1024` dan `thinking_config` minimal bagi model reasoning sehingga model sehat terbaca `READY` dan tidak terjebak `EMPTY_RESPONSE`. Rotasi kredensial kedaluwarsa secara aman melalui `socctl.py gemini set-key --verify --restart-workers`.

## Package ditolak

Periksa application identity, package type, version, minimum version, manifest file list, checksum, dan compile gates.

## Checksum mismatch

Jangan install. Pastikan ZIP dan `.sha256` merupakan pasangan yang sama dan file tidak di-rename setelah checksum dibuat.
