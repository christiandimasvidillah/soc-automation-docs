# Operational Runbooks

## AI provider unavailable

Switch to `JIRA_INTAKE_ONLY` or `PRIVACY_LOCAL_AI_ONLY`, keep Telegram enabled, verify no external call, restore the provider, then return to the intended profile.

## Circuit breaker open

Stop configuration changes, identify the fingerprint, inspect Jira/JQL/schema/provider, fix the root cause, wait for official recovery/cooldown, and verify recovery events.

## Partial Jira/SIEM

Use SHADOW/DISABLED, check live states, identify successful components, retry only the failed component, and audit the final state.

## Viewer failure

Check service, PID, process, listener, port, and HTTP response; restart through TUI and hard-refresh.

## Package failure

Do not reapply repeatedly. Check identity, type, version, minimum version, file list, checksum, compile output, staging, and dry-run; roll back if health fails after switching `current`.
