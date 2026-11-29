# Privacy, Local AI, and Gemini

## 3-Zone Zero-Standing-Raw Security Vault (v0.2.0)

- **Zone A (`shared/staging/raw_siem/`, `0700`)**: Ephemeral `.lease-{ticket}-{pid}-{ns}.raw.json` files are created via `O_CREAT | O_EXCL | O_WRONLY | O_NOFOLLOW` with `0600` permissions and zero-wiped plus unlinked at `0` seconds inside `try/finally`. Startup and periodic (`300s`) orphan sweeps clean crashed leases automatically.
- **Zone A-Q (`shared/staging/quarantine/`, `0700`/`0600`)**: Strict `24h` TTL quarantine (`RAW_QUARANTINE_TTL_HOURS=24`, configurable down to `0`) **exclusively** for tickets blocked by the *Fail-Closed Privacy Gate*, automatically wiped upon `retest` PASS or TTL expiry.
- **Zone B (`shared/audit_logs/sanitized/`, `0700`/`0600`)**: Stores only post-sanitization `{ticket}_sanitized.json` (`safe_payload`) and non-PII `{ticket}_signals.json` (`safe_intake_signals` for Auto-FP, sharing allowlist, and reconciliation), eliminating plaintext `hash_audit_*.csv` reverse maps completely.
- **Zone C (`shared/audit_logs/events/`, `0700`/`0600`)**: Stores append-only non-secret event streams (`privacy_vault.jsonl` & `ticket_events.jsonl`).

## Pipeline Controls

Local AI discovers sensitive categories and paths only. Python performs HMAC pseudonymization, structural redaction, controlled propagation, restricted-blob handling, and residual scanning. Gemini is called only when safe_for_ai is true and residual count is zero. AI output is checked again for secrets, identifiers, and decision format. Provider-off states are supported and are not automatically errors.
