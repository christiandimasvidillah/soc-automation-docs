# Daily Operations

## Startup

Open TUI, verify versions, run preflight/readiness, select safe action modes, start services, verify SocMaster/workers/services/providers/features, then inspect the first poll and alerts.

## Monitoring

Queue size, oldest ticket, lock age, last poll, circuit breakers, provider failures, disk, database integrity, logs, audit, history, and retention.

## Mode changes

Use TUI rather than editing state files except during emergency recovery. Review effective state and audit after one cycle.

## Shutdown

Graceful Stop ALL moves action engines to safe states, stops services, drains runtime, verifies PIDs/state, and records a maintenance audit.
