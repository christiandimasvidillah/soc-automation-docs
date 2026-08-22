# Configuration

## Configuration categories

### Secrets

Jira, SIEM, Telegram, Gemini, VirusTotal, and other credentials remain local. Dashboards may show only `CONFIGURED` or `MISSING`.

### Runtime

Polling intervals, JQL, timeouts, retries, worker counts, status names, paths, retention, and thresholds.

### Feature control

Profiles, configured flags, effective state, revisions, dependency reasons, and configuration hashes.

### Action policy

Auto-FP/manual modes, allowlists, rule scopes, evidence requirements, TTLs, rate limits, and circuit breakers.

## Operating profiles

- `FULL_AUTOMATION`
- `JIRA_INTAKE_ONLY`
- `PRIVACY_LOCAL_AI_ONLY`
- `AI_ANALYSIS_NO_AUTO_ACTION`
- `MAINTENANCE_SAFE_MODE`
- `CUSTOM`

## Configured versus effective

Configured is the operator choice. Effective is the result after profiles, dependencies, provider availability, and policy. A running service does not prove that a feature is effective.

## Safe change procedure

Check in-flight tickets, choose a profile/feature through TUI, review the effective preview, apply, record revision/hash, verify Dashboard and Viewer, test one polling cycle, and roll back configuration if required.
