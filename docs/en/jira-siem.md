# Jira and SIEM

## Jira intake

JQL retrieves tickets matching configured project and workflow states. Assignee is normalized to the automation account, advancing Open → L1 Analysis → `Waiting for User Confirmation` before analysis runs.

## Alert identity

The configured Alert ID custom field is authoritative, followed by controlled fallbacks (alert link, named fields, all fields). The resolved ID binds SIEM retrieval, audit records, and close verification.

## Jira Analysis Result write policy (v5.32.0)

- **Confirmed `FALSE POSITIVE:` verdicts**: Only when produced by the Sharing Allowlist, Automated Playbook Engine (full match, `confidence >= min_confidence`, zero blockers), or Gemini—and approved by `sanitize_ai_output()` and `_classify_fp_decision()` with zero ambiguity—the `FALSE POSITIVE:` result is written to the Jira Analysis Result custom field (`JIRA_ANALYSIS_RESULT_UPDATE = PASS`).
- **`MANUAL REVIEW REQUIRED:` verdicts (from Playbook, AI, or safety gate)**: The pipeline **does not write or update** the Jira Analysis Result custom field (`JIRA_ANALYSIS_RESULT_UPDATE = SKIPPED`, `MANUAL_REVIEW_REQUIRED_NO_JIRA_MUTATION`). The ticket stays untouched in `Waiting for User Confirmation`, while the `sanitize_ai_output()`-filtered summary is sent via Telegram notification only.

## SIEM close

Mandatory sequence for confirmed False Positives: write Jira Analysis Result → transition Jira to `False Incident` → transition Jira to `Done` → close SIEM alert with reason `False Positive`. If any Jira transition fails, SIEM is never closed.

## Partial state

If Jira completes but SIEM closure fails, partial recovery state is audited and retried safely without repeating Jira transitions blindly.
