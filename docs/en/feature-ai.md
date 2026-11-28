# Feature & AI Control Center

## Why the control center exists

A running worker process does not imply every pipeline stage is active. The Feature & AI Control Center separates operator configuration, upstream dependencies, AI provider readiness, and per-ticket effective state.

## Managed features

`jira_polling`, `siem_retrieval`, `privacy_sanitization`, `local_ai_detection`, `playbook_engine`, `gemini_analysis`, `virustotal_enrichment`, `sharing_allowlist`, `human_analysis_reconcile`, `soc_learning_observer`, `telegram_notification`, `status_web_viewer`, and `documentation_viewer`.

## Token-Saving Hybrid Resolution & Manual Review Policy (v5.33.3)

1. **Playbook First → Gemini Fallback**: When `playbook_engine` is effective (`ON`), `ACTIVE` playbooks are evaluated over `safe_payload` first. Only on a full match (`confidence_score >= min_confidence` default `0.90`, zero blockers, and approved by `_classify_fp_decision()`), Gemini is bypassed (`TOKEN_SAVING_PLAYBOOK_MATCH`), `FALSE POSITIVE:` is written to Jira, and the ticket closes automatically (`False Incident → Done` + SIEM alert closure).
2. **Dependency Cascade**: Turning off `jira_polling`, `siem_retrieval`, or `privacy_sanitization` automatically blocks `playbook_engine` and `gemini_analysis` fail-closed while preserving the root-cause reason.
3. **`MANUAL REVIEW REQUIRED` Policy**: Whenever the final verdict is `MANUAL REVIEW REQUIRED`, the pipeline **skips writing or updating** the Jira Analysis Result custom field, leaves the ticket in `Waiting for User Confirmation`, and sends the output-sanitized explanation via Telegram notification only.

## Gemini API & Model Center (Key Rotation & Live Quota Probe)

Through **`[F] Feature Control Center` → `Gemini API & Model Center`** or `socctl.py gemini {status,probe,set-key,audit}`, operators inspect the non-secret 12-hex SHA-256 `key_fingerprint`, run zero-token `models.list()` model discovery, execute minimal 4-token live readiness probes (`--generate` classifying `READY`, `QUOTA_LIMITED`, `OVERLOADED`, `UNAVAILABLE`, or `AUTH_INVALID` with automatic secret redaction), and rotate `GEMINI_API_KEY` via masked hidden input.

## Idle / Non-Mutating Mode (`IDLE_NON_MUTATING` — v5.33.3)

Through **`[F] Feature Control Center` → `Idle / Non-Mutating mode`** or CLI `python3 manager/socctl.py mode {idle,resume,status}`, operators keep workers online and `healthy`/`ready` for live diagnostics and `shared/.env` hot-reload while silencing all mutations across Jira, SIEM, Telegram, the Playbook Engine, Auto-FP, and Human Disposition Reconcile.

## Per-ticket snapshots

At the start of ticket processing, the feature revision and configuration hash are captured so subsequent profile edits apply cleanly to future polling cycles without mixing in-flight decisions.
