# Jira & SIEM Integration

## Jira intake

Search configured JQL, extract ticket context, assign as needed, validate Open/L1/Waiting status, acquire a persistent lock, store the feature snapshot, and transition the workflow.

## SIEM evidence

Read alert identity from ticket context, query only when effective ON, validate count and identity, keep raw evidence local, then pass it into the privacy pipeline.

## Actions and partial state

Jira and SIEM actions are verified after execution. If Jira succeeds and SIEM fails, save a partial outcome and retry only SIEM. Idempotency prevents repeating completed actions.
