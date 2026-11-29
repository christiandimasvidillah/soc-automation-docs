# Operational and Incident Runbooks

## Managing the Automated Playbook Engine

1. **Mining Candidates**: Run **Playbook Engine Center → Generate candidates from sanitized audits** (dry-run first) over `*_sanitized.json` files. Never feed `*_raw.json` files.
2. **Defining Safety Blockers**: Before approving any `CANDIDATE`, attach explicit `blockers` (e.g., privileged accounts, remote admin ports, threat-intel indicators) via `playbook_manager.py update <id> --file <json>`.
3. **Synthetic Verification & Activation**: Validate with `socctl.py playbook test --synthetic` or a sanitized fixture, then `Approve` via TUI/CLI and confirm the `playbook_engine` feature flag is `ON`.
4. **Investigating Blocked or Near-Miss Executions**: When metrics report `blocked` or `confidence_below_threshold`, inspect the ticket in `Waiting for User Confirmation` before tuning conditions; never lower `min_confidence` below what the technical evidence strictly justifies.

## Triaging `MANUAL REVIEW REQUIRED` Tickets

Whenever the final verdict is `MANUAL REVIEW REQUIRED`, the automation intentionally **skips writing** the Jira Analysis Result custom field and leaves the ticket in `Waiting for User Confirmation`. Analysts should read the sanitized reasoning in the Telegram notification, inspect SIEM/local sanitized evidence as needed, and record the final disposition in Jira.

## Jira outage
Allow the intake circuit breaker to protect polling, resolve connectivity/rate limits, and verify recovery alerts.

## SIEM outage
Switch to `JIRA_INTAKE_ONLY` if intake must continue; never generate analysis without evidence.

## Local AI outage
Disable Local AI to rely on deterministic sanitization where policy permits, or switch to `JIRA_INTAKE_ONLY`.

## Gemini outage
When `playbook_engine` is `ON` and `gemini_analysis` is turned `OFF`, alerts matching an `ACTIVE` playbook still auto-close deterministically with zero Gemini calls, while non-matching alerts stay safely in `Waiting for User Confirmation` with Telegram notification.

## Stuck tickets
Inspect the Observability/Stuck Report, review leases/cooldowns/failures, re-run privacy tests if applicable, and requeue once resolved.

## Viewer failure
Verify tmux/service state, `127.0.0.1` binding, port availability, and logs, then restart the viewer.
