# SOC Automation — Complete Operations Manual

> **Primary language:** Indonesian (full English parity) · **Documentation version:** 1.4.2 (`epoch: 2` · General Availability / GA) · **Edition:** *Gemini · Antigravity Edition* · **Architect:** *Dimas Vidillah Christian* (epoch-compatible with stable baseline `5.33.3`).

This official manual is published on GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`) as the authoritative operational reference for SOC Automation: initial deployment, **All-in-One Configuration Center (`0600`)**, **Anti-Lag Split-Pane 7-Hub TUI `1.4.2`** (`7.5s` TTL cache, `erase()+noutrefresh()/doupdate()`, explicit `TUI v1.4.2 | Runtime v...` header, Plain-Text mode `[T]`, Sanitized Copy `[C]`, and stdlib `.env` fallback), **SIEM Security Operations Console (`127.0.0.1:8765`, pure read-only `0-write`, `Console v1.4.2 | Runtime ...` footer, local-first `viewer_static` resolution)**, **Playbook Engine, Autonomous Non-AI Miner & Jira FP Backfill (`soc-playbook-miner.service`)**, **Telegram 4-Topics, Interactive Playbook Approval & Remote Control Panel (`TELEGRAM_TOPIC_*`, `soc-control-bot`)**, Zero-Standing-Raw Privacy Vault, Local AI, Gemini (with 24h `404` auto-quarantine), Auto-FP (with Option A all-path strict assignee guard), blue/green supervision (`soc-antigravity`), and version history.

## Learning path

1. Read **System Overview** and **Architecture**.
2. Follow **Installation** (including `scripts/install_windows_launcher.ps1` on Windows/WSL).
3. Complete **Configuration** via **All-in-One Config Center (`[3]`)** and run **Test Connection**.
4. Use **TUI Reference (7-Hub)** for daily operations and sanitized incident inspection.
5. Follow **Runbooks** during incidents or when reviewing candidate playbooks.

## Security boundaries

- Never place real `.env` files, tokens, API keys, raw SIEM JSON (`*_raw.json`), production databases, ticket attachments, internal organization domains, or private keys into documentation, public audit artifacts, or unsanitized clipboard text.
- Never bypass the privacy gate, playbook safety blockers, or `_classify_fp_decision()`.
- The local Status Web Viewer (`127.0.0.1:8765`) binds exclusively to `127.0.0.1`; official bilingual documentation is hosted on GitHub Pages.
- Normal operations run through the 7-Hub TUI; `socctl.py` commands are reserved for validated automation and recovery.
