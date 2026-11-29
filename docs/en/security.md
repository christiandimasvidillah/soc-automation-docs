# Security and Hardening

- Bind Status and Documentation Viewers exclusively to `127.0.0.1` and reject all HTTP write methods.
- Enforce `Content-Security-Policy`, `X-Frame-Options`, `Cache-Control: no-store`, and `X-Content-Type-Options: nosniff`.
- Store secrets in `0600` permission-restricted `shared/.env` loaded authoritatively (`override=True`).
- Rotate `GEMINI_API_KEY` exclusively via hidden input (`socctl.py gemini set-key` using `getpass`/`--stdin` or masked TUI `1.32.0` prompts); reject raw keys in CLI arguments so secrets never leak through process listings.
- Persist `shared/.env` updates with `fcntl.flock`, optional fail-closed live verification (`--verify`) prior to disk mutation, `chmod 0600`, `fsync`, and atomic `os.replace`; record only non-reversible 12-hex SHA-256 fingerprints in `0600` append-only `shared/audit_logs/gemini_key_rotation_audit.jsonl` (`secrets_disclosed: false`).
- Scrub all diagnostic and live-probe error strings through `redact_secrets()` (`AIza...`, `AQ....`, `gh[pousr]_...`, and `api_key=`/`token=`/`secret=`/`password=`/`authorization=` patterns).
- **3-Zone Zero-Standing-Raw Vault Isolation (`v0.2.0`)**: Pre-sanitization SIEM JSON is leased exclusively inside `Zone A` (`shared/staging/raw_siem/`, `0700`/`0600` `O_EXCL|O_NOFOLLOW`) and zero-wiped plus unlinked at `0` seconds inside `try/finally` (reinforced by startup and `300s` periodic orphan sweeps). `Zone A-Q` (`shared/staging/quarantine/`, `0700`/`0600`, strict `24h` TTL) holds only tickets blocked by the *Fail-Closed Privacy Gate*; plaintext `hash_audit_*.csv` reverse maps are eliminated; and TUI/downstream readers access `Zone B` (`shared/audit_logs/sanitized/`) and `Zone C` (`shared/audit_logs/events/`) exclusively.
- Keep sanitized audit trails and SQLite databases isolated under `shared/`.
- Validate package identity, path safety, SHA-256 hashes, minimum version, and fail-closed secret scans (`0` findings) on every patch and full installer archive.
- Apply least-privilege credentials across Jira, SIEM, Telegram, Gemini, and VirusTotal, never paste secret-bearing output into tickets or chats, and review retention/backups regularly.
