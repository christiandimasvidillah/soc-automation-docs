# Feature & AI Control Center

## Why the control center exists

A running service does not mean a feature is effectively enabled. The Control Center separates operator configuration, dependencies, provider availability, policy, and effective state.

## Main features

`jira_polling`, `siem_retrieval`, `privacy_sanitization`, `local_ai_detection`, `gemini_analysis`, `virustotal_enrichment`, `sharing_allowlist`, `telegram_notification`, `status_web_viewer`, and `documentation_viewer`.

## Per-ticket snapshots

When processing begins, the feature revision and configuration hash are saved. Later profile changes affect new tickets; in-flight tickets retain their initial snapshot for audit consistency.

## AI OFF flow

```text
Ticket found
→ assign
→ normalize Jira status
→ snapshot feature config
→ skip SIEM
→ skip privacy / Local AI / Gemini
→ send Telegram
→ mark intake-only result
```

## Safe switching

Check in-flight tickets, change the profile through TUI, review effective state, apply, test one ticket, and inspect audit/configuration revision.
