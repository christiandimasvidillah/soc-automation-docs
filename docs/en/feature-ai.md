# Feature and AI Control Center

## Individual features

- `jira_polling`: ticket polling and intake.
- `siem_retrieval`: SIEM alert retrieval into `Zone A` staging leases.
- `privacy_sanitization`: deterministic sanitization and fail-closed privacy gate.
- `local_ai_detection`: sensitive-path discovery via Local AI.
- `playbook_engine`: deterministic **Automated Playbook Engine** evaluation over `safe_payload` for token-saving False Positive finalization prior to Gemini.
- `gemini_analysis`: cloud AI fallback analysis after privacy approval (automatically bypassed on a full, unblocked Playbook match).
- `virustotal_enrichment`: public IP reputation enrichment.
- `sharing_allowlist`: multi-provider cloud collaboration policy evaluation (`cloud_collab_allowlist`: *Google Workspace Drive* & *SharePoint/OneDrive*) against approved identities and domains.
- `human_analysis_reconcile`: human disposition reconciliation.
- `soc_learning_observer`: non-mutating learning observation recorder.
- `telegram_notification`: operator Telegram alerts.
- `status_web_viewer`: local read-only status viewer (`127.0.0.1:8765`).
- `jira_assignee_takeover`: controls takeover of Jira tickets already owned by another analyst (default `OFF`; Option A strict guard across Intake, Disposition, and Auto-FP `Waiting`).

> **`v0.4.0` Note**: The local runtime `documentation_viewer` (`:8766`) was permanently retired and automatically migrated out of `feature_flags.json`. Official bilingual documentation is served via GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/` or `socctl.py docs`).

## Token-Saving Hybrid Resolution & Manual Review Policy (Gemini · Antigravity Edition)

1. **Playbook First → Gemini Fallback**: When `playbook_engine` is effective (`ON`), `ACTIVE` playbooks are evaluated on `safe_payload` first. Only on a full match (`confidence >= min_confidence`, zero blockers, approved by `_classify_fp_decision()`), Gemini is skipped (`TOKEN_SAVING_PLAYBOOK_MATCH`), `FALSE POSITIVE:` is written to the Jira Analysis Result field, and the ticket closes (`False Incident → Done` + SIEM close).
2. **Dependency Cascade**: Disabling `jira_polling`, `siem_retrieval`, or `privacy_sanitization` automatically blocks `playbook_engine` fail-closed while preserving the root-cause reason. `playbook_engine` remains operational even when `gemini_analysis` is `OFF` (zero-token deterministic mode).
3. **`MANUAL REVIEW REQUIRED` Policy**: Whenever the final verdict is `MANUAL REVIEW REQUIRED` (from AI, Playbook fallback when Gemini is `OFF`, `output_privacy` withholding, or safety-gate rejection), the Jira Analysis Result custom field is **not written or updated**, the ticket stays in `Waiting for User Confirmation`, and the sanitized summary is delivered via Telegram only.

## Gemini API & Model Center (Key Rotation & Live Quota Probe)

Through **`[F] Feature Control Center` → `Gemini API & Model Center`** (or CLI `socctl.py gemini ...`), operators manage credentials and inspect live model readiness without exposing API keys:

- **`gemini status`**: displays credential configuration state, non-secret 12-hex SHA-256 `key_fingerprint`, `shared/.env` `0600` permission check, primary/fallback rotation order, and active cooldown/circuit state.
- **`gemini probe` (Zero-Token Discovery)**: invokes live `models.list()` to compare account-enabled `generateContent` models against the configured SOC candidate chain (`AVAILABLE` vs `NOT_LISTED`).
- **`gemini probe --generate` (Live Quota/Readiness Ping)**: runs a minimal readiness check across candidate models and classifies each model as `READY`, `QUOTA_LIMITED` (`429`), `OVERLOADED` (`503`), `UNAVAILABLE` (`404`), or `AUTH_INVALID` (`401`/`403`) with automatic secret redaction.
- **`gemini set-key` & `gemini audit`**: rotates `GEMINI_API_KEY` via hidden input (`getpass`/`--stdin`), writes `shared/.env` atomically (`0600`), triggers client hot-reload, and inspects fingerprint-only rotation audit logs.

## 24-Hour Auto-Quarantine for Gemini 404 Models (`v1.2.0`)

Starting in **`v1.2.0`**, `gemini_manager.py` separates `404` / `NOT_FOUND` errors (`_is_model_not_found_error`) from generic unavailable errors:

- **Atomic `0600` Persistent Quarantine**: Models returning `404` / `NOT_FOUND` are persisted in `<SOC_ROOT>/shared/gemini_model_quarantine.json` (`tempfile` + `chmod 0600` + `os.replace`) with an `86400`-second TTL (`quarantined_at`, `expires_at`, `reason`, `alert_sent_at`), excluded from `_discover_models()` and `_ordered_usable_models()` until `time.time() >= expires_at`, and automatically restored upon expiry.
- **Strictly Read-Only Observability (`0-write`)**: `get_rotation_snapshot()` and `ai_health.snapshot(..., read_only=True)` expose `quarantined_models` with `remaining_ttl_seconds` and exclude active quarantined models from the candidate list with zero disk writes.
- **1x Sanitized Operational Alert**: Dispatches at most one Telegram alert per model per 24h window (`code="GEMINI_MODEL_QUARANTINED_404"`, `component="gemini_manager"`, `severity="WARNING"`, `fingerprint=f"gemini_404:{model_name}"`, `dedupe_seconds=86400`) carrying `model` and `quarantine_hours=24`, without interrupting fallback rotation when alert delivery errors occur.

## Profiles

### FULL_AUTOMATION
Enables the core pipeline including `human_analysis_reconcile` (`playbook_engine` and `soc_learning_observer` remain opt-in `OFF` until explicitly enabled).

### JIRA_INTAKE_ONLY
Keeps Jira polling, assignment, intake transition, and Telegram ON while disabling SIEM, Local AI, Playbook, Gemini, VT, and allowlists.

### PRIVACY_LOCAL_AI_ONLY
Runs SIEM retrieval, deterministic sanitization, privacy gate, and Local AI with Playbook auto-close and Gemini OFF.

### AI_ANALYSIS_NO_AUTO_ACTION
Runs AI analysis with automatic closure (`playbook_engine`) disabled so analysts retain disposition ownership.

### HUMAN_DISPOSITION_AUTO_RECONCILE
Dedicated to verified human disposition reconciliation without new AI calls.

### IDLE_NON_MUTATING
Keeps `SocMaster`, `Blue`/`Green` workers, and `status_web_viewer` online and `healthy`/`ready` for live diagnostics and hot-reload while silencing all mutations across Jira tickets, SIEM alerts, Telegram notifications (including operational alerts), `playbook_engine`, `autofp`, and `human_analysis_reconcile`. Automatically saves the prior active profile (`0600`) for one-step `resume`.

### MAINTENANCE_SAFE_MODE
Disables intake, AI, notifications, and automated actions during maintenance windows.

### CUSTOM
Reflects individual feature toggles; always inspect effective dependency reasons in the Feature & AI Dashboard.

## AI & Playbook status

Local AI reports provider, model, endpoint, reachability, and mode. Gemini reports preferred/allowed models, mode, credential presence, non-secret `key_fingerprint`, and availability without ever exposing keys. The Playbook summary reports `gemini_calls_avoided` and runtime manual-review Jira-skip counters.
