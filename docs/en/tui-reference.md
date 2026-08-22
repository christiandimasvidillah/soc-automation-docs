# TUI Reference

## General navigation

Use arrow keys, Enter, and the footer-defined back action. The TUI must run directly in an interactive terminal.

## Dashboard

Runtime/TUI versions, active slot, master, workers, health, services, feature profile, AI provider/model, viewers, database, and live tickets.

## Runtime Control

Live processing, ghost reconciliation, observability/history, worker restart, Start ALL, Graceful Stop runtime, and Graceful Stop ALL.

## Update Manager

Package inspection, checksum, readiness, dry-run, transactional runtime apply, Manager/TUI update, deployment status, and rollback.

## Diagnostics

Configuration preflight, privacy regression, Local AI schema/model, runtime health, backup verification, release qualification, action-engine diagnostics, and filesystem checks.

## Maintenance

Retention, cleanup, allowlists, ticket reprocessing, live reconciliation, secret scan, Safe Full Installer build, installer ZIP scan, compilation, and tests.

## Status interpretation

`HEALTHY/RUNNING/ACTIVE` is proven healthy; `READY/STANDBY/SHADOW` is available but not full action; `FAILED/DEAD/STOPPED` requires action; `UNKNOWN` is insufficient evidence.
