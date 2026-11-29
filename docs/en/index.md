# SOC Automation — Complete Operations Manual

> **Primary language:** Indonesian (full English parity) · **Documentation version:** 0.4.0 (`epoch: 2` · Pre-release toward `1.0.0`) · **Edition:** *Gemini · Antigravity Edition* · **Architect:** *Dimas Vidillah Christian* (epoch-compatible with stable baseline `5.33.3`).

This official manual is published on GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`) as the authoritative operational reference for SOC Automation: initial installation, fail-closed `.env` configuration, the modular `soc_automation/` package, Control TUI `0.4.0`, Jira, SIEM, the Zero-Standing-Raw Privacy Vault, Local AI, Automated Playbook Engine, `cloud_collab_allowlist` collaboration policy, Gemini (including hidden-input `GEMINI_API_KEY` rotation & live model/quota readiness probes), Telegram, Auto-FP, blue/green supervision under the `soc-antigravity` `tmux` session, Status Web Viewer, audit trails, maintenance, cross-epoch updates, rollback, troubleshooting, validation tests, and version history.

## Learning path

1. Read **System Overview** and **Architecture**.
2. Follow **Installation** for initial deployment.
3. Complete **Configuration** and run **Preflight & Readiness**.
4. Use the **TUI Reference** (including `[P] Playbook Engine Center` and `[7] Viewer & Documentation`) for day-to-day operations.
5. Follow **Runbooks** during incidents or when reviewing candidate playbooks.

## Security boundaries

- Never place real `.env` files, tokens, API keys, raw SIEM JSON (`*_raw.json`), production databases, ticket attachments, internal organization domains, or private keys into documentation or public audit artifacts.
- Never bypass the privacy gate, playbook safety blockers, or the `_classify_fp_decision()` decision gate.
- The local Status Web Viewer (`127.0.0.1:8765`) binds exclusively to `127.0.0.1`; the local runtime Documentation Viewer (`:8766`) was permanently retired in `v0.4.0` in favor of official GitHub Pages documentation.
- Normal operations run through the TUI; CLI commands are reserved for controlled automation and recovery.
