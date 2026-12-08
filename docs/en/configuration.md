# Configuration

## Fail-Closed Shared `.env` & Authoritative Hot-Reload

The shared `.env` contains `JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, `JIRA_ACCOUNT_ID`, `SIEM_API_BASE_URL`, `ELASTIC_API_KEY`, `GEMINI_API_KEY`, `HASH_SECRET_KEY`, `TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, Local AI, polling, worker, timeout, and policy settings. Starting in **`v0.4.0`**, organization endpoints and identifiers (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, and `SIEM_API_BASE_URL`) are **strictly required (`get_required_env`) with zero hardcoded fallbacks**, keeping source code free of organization-specific domains. Secret values are never displayed (`CONFIGURED` or `MISSING` only). `shared/.env` is loaded authoritatively (`override=True`) over inherited shell, `tmux`, or `systemd --user` environment variables, and `GEMINI_API_KEY` updates are hot-reloaded dynamically via `resolve_live_gemini_api_key()` (resetting the Gemini client and model rotation cache without exposing secret values). Starting in **`v0.8.0`**, `config.py` includes a **stdlib `.env` graceful fallback** so the TUI also launches cleanly via system `/usr/bin/python3` without `python-dotenv`.

## All-in-One Configuration Center (`.env` Safe Editor `0600` — v0.8.0)

Through **Hub `[3] All-in-One Config & Gemini AI Center`** in the TUI or `socctl.py config {status,set,test}`, operators manage settings safely without opening `shared/.env`:

- **Coverage**: Jira (`JIRA_DOMAIN`, `JIRA_PROJECT_KEY`, credentials), Elastic SIEM (`SIEM_API_BASE_URL`, `ELASTIC_API_KEY`), Gemini (`GEMINI_API_KEY`) & `HASH_SECRET_KEY`, Telegram (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`, topic routes `TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, `TELEGRAM_TOPIC_OPS_HEALTH`, `TELEGRAM_TOPIC_PLAYBOOK_APPROVAL`, plus mandatory fail-closed approver IDs `TELEGRAM_APPROVER_USER_IDS` with dynamic hot-reload), Autonomous Playbook Miner & Jira FP Backfill settings (`PLAYBOOK_MINER_INTERVAL_SECONDS=1800`, `PLAYBOOK_MINER_MIN_FP=10`, `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, `PLAYBOOK_MINER_JIRA_JQL`, `PLAYBOOK_MINER_AI_ASSIST=false`), `RAW_QUARANTINE_TTL_HOURS` (`0`–`24`), and Storage Lifecycle bounds (`MAX_BACKUP_ARCHIVES`, `BACKUP_BEFORE_RETENTION_DAYS`, `JSONL_ROTATE_MAX_MB`, `JSONL_RETENTION_DAYS`).
- **Masked Input & Atomic Persistence**: sensitive fields use masked prompts (`getpass`/`--stdin`) and never reveal plaintext values or prefixes; only 12-hex SHA-256 fingerprints (`fp=...`) are displayed or logged. Writes use `O_CREAT | O_EXCL | O_WRONLY | O_NOFOLLOW` + `chmod 0600` + `fcntl.flock` + `fsync`, paired with live **Test Connection** checks.

## Safe `GEMINI_API_KEY` Rotation (Hidden Input & Atomic `0600`)

Operators can rotate `GEMINI_API_KEY` without opening `shared/.env` or exposing keys in terminal logs or shell history:

- **TUI**: open **`[F] Feature Control Center`** or **`[6] Diagnostics` → `Gemini API & Model Center` → `Update/rotate GEMINI_API_KEY (hidden input)`**. Input is masked and piped over closed `stdin`.
- **CLI**: run `python3 manager/socctl.py gemini set-key [--verify] [--restart-workers]` (hidden `getpass` prompt) or pass `--stdin` for non-interactive automation. Passing raw keys as CLI flags is rejected so secrets never appear in `ps` or `/proc`.
- **Validation & Atomic Persistence**: candidate keys undergo strict format checks (`20–256` URL-safe characters, rejecting whitespace and placeholders) and optional live `models.list()` verification (`--verify`) before modifying disk state, then write atomically (`fcntl.flock` + `mkstemp` + `chmod 0600` + `fsync` + `os.replace`) while preserving comments and unrelated `.env` entries.
- **Fingerprint Audit Trail**: append-only `0600` records in `shared/audit_logs/gemini_key_rotation_audit.jsonl` store only non-reversible 12-hex SHA-256 fingerprints (`previous_fingerprint` → `new_fingerprint`, `secrets_disclosed: false`).

## Feature Flags, Deprecated Flag Migration & Effective State

Feature flags (`shared/control/feature_flags.json`) are stored atomically with locking, revisions, hashes, backups, restricted permissions, and append-only audit logs. Web viewer queries strictly use **`read_only=True`** so `GET` requests never create `.tmp` files or write to `SOC_ROOT`. Retired flags such as `documentation_viewer` (removed in `v0.4.0`) are automatically pruned during operator `load()` and `resume` migrations without breaking existing state files. Under `FULL_AUTOMATION`, `human_analysis_reconcile` is enabled so `False Incident` tickets automatically close in Elastic SIEM and transition to `Done` in Jira even when the Jira `Analysis Result` custom field is empty. Configured ON differs from Effective ON; blockers, not-applicable states, and provider unavailability are surfaced explicitly. Gemini depends on SIEM retrieval and privacy sanitization.
