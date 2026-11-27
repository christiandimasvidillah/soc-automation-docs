# Jira & SIEM Integration

## Jira intake

1. Searches active issues via configured JQL.
2. Extracts ticket key, workflow status, assignee, summary, and alert references.
3. Normalizes assignment on Open/L1/Waiting tickets to the automation account and acquires a persistent lease.
4. Advances issues cleanly to `Waiting for User Confirmation` before analysis starts.

## Jira Analysis Result write policy (v5.32.0)

- **Confirmed `FALSE POSITIVE:` verdicts**: Written to the Jira Analysis Result custom field prior to `False Incident → Done` transitions and SIEM closure. If the Jira screen omits the Analysis Result field, automatic closure still proceeds once every safety gate has passed.
- **`MANUAL REVIEW REQUIRED:` verdicts**: The pipeline **does not write or update** the Jira Analysis Result custom field, keeping the issue clean in `Waiting for User Confirmation` and delivering the sanitized summary exclusively via Telegram.

## `FULL_AUTOMATION` auto-close with empty Analysis Result

When an analyst reviews a `Waiting for User Confirmation` ticket (whose Analysis Result field is empty) and transitions it to `False Incident`, both the `FULL_AUTOMATION` poller and `Human Disposition Auto-Reconcile` service verify assignee ownership (`STATUS_ASSIGNEE_CONFIRMED`) and alert identity, close the SIEM alert, confirm SIEM `closed` status, and transition the Jira issue to `Done`.
