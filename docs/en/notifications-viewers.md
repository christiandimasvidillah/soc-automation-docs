# Telegram, Status Viewer, and Official Documentation Portal

## Telegram notifications (Multi-Topic Routing)

Telegram receives ticket metadata (`[SOC Automation]` with dynamic `JIRA_PROJECT_KEY` resolution) and analysis summaries strictly filtered through `sanitize_ai_output()`, supporting 4 optional supergroup topic thread IDs (`TELEGRAM_TOPIC_TRIAGE`, `TELEGRAM_TOPIC_AUTO_CLOSE`, `TELEGRAM_TOPIC_PRIVACY_ERRORS`, and `TELEGRAM_TOPIC_OPS_HEALTH`):

- **Confirmed False Positive (Playbook / Cloud Collab Allowlist / AI)**: Delivers the auto-close summary after the Jira Analysis Result field is updated and the ticket transitions `False Incident → Done`.
- **`MANUAL REVIEW REQUIRED`**: Serves as the sole channel delivering the analysis summary to SOC analysts, while the Jira Analysis Result custom field is intentionally left untouched and the ticket remains in `Waiting for User Confirmation`. Any IP addresses, emails, URLs, sanitizer tokens, or secret-like blobs are redacted or withheld fail-closed prior to Telegram delivery.
- **Intake-only**: Explicitly notes that SIEM retrieval and AI analysis were disabled by the active profile.

## Local SIEM Security Operations Console (`http://127.0.0.1:8765`)

Renders a full-viewport obsidian dark SIEM Security Operations Console (*strict read-only* with **0 disk writes to `SOC_ROOT`**, local-first `viewer_static` directory resolution before falling back to `SOC_ROOT/current/viewer_static`, **`Console v1.0.3 | Runtime ...`** rail footer identity, strictly bound to **`127.0.0.1:8765`**, rejecting `0.0.0.0`, silent client disconnect handling, **Gemini · Antigravity Edition** · *Architected by Dimas Vidillah Christian*): a 6-view *Collapsible Left Navigation Rail* (*Threat Overview, Discover / Security Events, Live Pipeline, Playbook & Auto-FP, Privacy Vault & Audit, System & Service Health*), *Global Top Query & Time Bar* (`15m`–`All`, Auto-Refresh `Off/5s/15s/30s`), 4+ 12-column SVG charts (*Stacked Histogram, Severity Donut, Top Rules/Stages, Disposition Breakdown*), paginated sortable tables (`15/25/50`) backed by `/api/events` & `/api/incidents`, and a slide-over *Right Flyout Inspector* (`Table View` & `Sanitized JSON`). Never exposes raw SIEM payloads, prompts, tokens, or PII. Managed via `socctl.py dashboard {start,stop,status,open}`, Hub `[1]`, or the **`[W]`** shortcut.

## Official Documentation Portal (GitHub Pages)

Starting in **`v0.4.0`**, the local runtime Documentation Viewer (`soc_docs_server.py` / port `8766` / `docs_static/`) was permanently retired to reduce local runtime service surface and installer size. Official bilingual documentation (Indonesian & English) is published exclusively on GitHub Pages at **https://christiandimasvidillah.github.io/soc-automation-docs/** and its URL is surfaced directly in the TUI (**`[7] Viewer & Documentation`** or **`[H]`**) and via CLI (`python3 manager/socctl.py docs`).

## Gemini Model Telemetry (`v1.0.2`)

- **Telegram Notifications**: The `Source` line attributes the exact active Gemini model (`AI Analysis (Gemini) · <model>`) alongside `Playbook (Non-AI)` and `Shared Allowlist (Non-AI)`.
- **Web SIEM Console (`/api/ai-models`)**: The **Threat Overview** tab includes the **Gemini Model Output Analytics** panel with a model selector dropdown (19 configured models), 4 KPI tiles, SVG outcome/comparison charts (*False Positive* vs *Waiting* vs *Failed/Blocked*), and a per-model alert table (strictly `read-only`, `0-write`, and `secrets_disclosed: false`).

## Live Queue Hygiene & Strict CSP Compliance (`v1.0.3`)

- **Active Queue Filtering (`/api/tickets` & `active_in_flight`)**: The **Live Ticket Processing (`ACTIVE IN-FLIGHT QUEUE`)** view filters out terminal statuses (`COMPLETED`, `DISMISSED`, `FAILED`, `ERROR`, `BLOCKED`, `RETRY_WAIT`, `SIEM_RETRY_WAIT`, `SIEM_RETRY_EXHAUSTED`), terminal reconciliation stages (`HUMAN_RECONCILE_RETRY_WAIT`, etc.) beyond a 30s grace window, and dead-PID records (`pid >= 2`, age > 60s) in strict read-only (`0-write`) mode, while keeping full 30-day `FAILED` audit trails intact in *Retained Pipeline History*.
- **Strict CSP Compliance**: All panel styling in `viewer_static/index.html` uses stylesheet classes in `viewer_static/app.css` (zero inline `style=` attributes) matching `Content-Security-Policy: style-src 'self'`.
