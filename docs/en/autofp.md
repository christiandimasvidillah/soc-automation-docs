# Auto-FP, Playbook Engine, and Manual Reconciliation

## Automated Playbook Engine (Token-Saving False Positive Finalization)

Starting in Release **5.32.0** (*Gemini · Antigravity Upgrade*), the ticket pipeline evaluates deterministic Playbooks prior to invoking Gemini:

- **Sanitized Input Only**: Evaluates strictly against `safe_payload` after `PrivacyManager` passes (never reads raw SIEM JSON).
- **Fail-Closed Evaluation Order**:
  1. Verifies the `playbook_engine` feature flag is effective (`ON`) and the playbook is `ACTIVE` (`enabled=true`, non-expired, schema-valid).
  2. Matches `kibana.alert.rule.name` (with safe fallback to the Jira ticket `summary` if sanitizer tokens appear).
  3. Evaluates `blockers` first — if any blocker matches or errors, auto-close is immediately denied (and also blocks auto-close even if fallback AI returns `FALSE POSITIVE:`).
  4. Evaluates all required `conditions.all_of` and optional `supporting` conditions to compute `confidence_score`.
  5. Only when every `all_of` condition holds, `confidence_score >= min_confidence` (default `0.90`, hard floor `0.80`), and the generated verdict passes `validate_analysis_result()`, `sanitize_ai_output()`, and `_classify_fp_decision()`, Gemini is bypassed (`TOKEN_SAVING_PLAYBOOK_MATCH`), `FALSE POSITIVE:` is written to Jira Analysis Result, the ticket transitions `False Incident → Done`, and the SIEM alert is closed.
- **Non-Qualifying Alerts**: If unmatched, low-confidence, or blocked, the ticket is never forced to `False Incident`/`Done` and stays in `Waiting for User Confirmation` whenever the final outcome is `MANUAL REVIEW REQUIRED`.
- **Atomic Storage & Candidate Generation**: Stored in `shared/playbooks/playbooks.json` via `fcntl.flock` + atomic replace (`0600`), audited in `shared/audit_logs/playbook_changes.jsonl` and `playbook_executions.jsonl`. Candidate generation mines stable technical fields strictly from `*_sanitized.json` files and stores rules as inactive `CANDIDATE` (`enabled=false`) entries until explicitly approved.
- **100% Non-AI Deterministic Pattern Miner (`v0.8.0` · `soc_automation/playbooks/pattern_miner.py`)**: Performs zero-LLM recurring pattern mining and deterministic handling recommendations (`socctl.py playbook mine-patterns` / `recommend`) from Zone B `*_sanitized.json` signatures, local risk signals, and validated dispositions (`STATUS_ASSIGNEE_CONFIRMED`), preserving every fail-closed safety gate.
- **Autonomous Playbook Miner, Jira FP Backfill & Telegram Interactive Approval (`v1.0.6` · `soc-playbook-miner.service`)**: Scheduled background service running every `30 minutes` (`PLAYBOOK_MINER_INTERVAL_SECONDS=1800`, minimum `10` confirmed FPs via `PLAYBOOK_MINER_MIN_FP`) running rate-limited Jira FP label synchronization and *Zero-Standing-Raw* SIEM alert sanitization (`jira_fp_backfill.py`, `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, Non-AI default `PLAYBOOK_MINER_AI_ASSIST=false`) followed by a 5-layer adversarial gate (`0` ticket-level & HAR rule-level Valid Incident conflicts, `0` collateral blocker vetoes, strict `allow_system_signed` vendor + non-user-writable executable locking alongside dual single-user + single-host `twg-upkeep.vbs` isolation, and rejection of `high`/`critical` severities or `TERM_...` tokenized fields). Passing candidates enter `PENDING_APPROVAL` (`enabled=false`, never auto-activated) and dispatch sanitized Telegram inline cards to `TELEGRAM_TOPIC_PLAYBOOK_APPROVAL` (or fallback `TELEGRAM_TOPIC_AUTO_CLOSE`) with **Aktifkan** (atomic promotion + `0600` backup), **Ulas Lagi** (`REVIEW` state + raised re-evaluation target), and **Tolak** (`REJECTED` + persistent fingerprint suppression in `shared/playbook_approval.sqlite3` `0600`, also storing `jira_fp_backfill`). Button actions fail closed unless the sender's numeric Telegram ID matches `TELEGRAM_APPROVER_USER_IDS` in `shared/.env` (hot-reloaded dynamically) under a single-poller `flock` (`shared/control/telegram_getupdates.lock`).

## SMB evidence

SMB evidence is constrained to rule, host, process, source, destination port, and time window. Scoped fan-out destinations are evaluated as a cluster.

## No-observed-success

Requires no established/authentication/transfer/success evidence, clean VirusTotal fan-out, and no high-risk blockers.

## Controlled Auto-FP

Uses kill switches, project scoping, eligibility checks, and hourly/daily rate caps. Dry-run produces `WOULD_APPLY` without mutation.

## Background Auto-FP

Modes are DISABLED, SHADOW, APPROVAL, LIMITED, and GLOBAL with per-ticket binding, TTL, UUID/hash verification, idempotency, and a fail-closed circuit breaker.

## Manual False-Incident

Validates project scope, owner/assignee, analysis presence, raw audit, alert identity, and status before transitioning Jira to Done and closing SIEM.
