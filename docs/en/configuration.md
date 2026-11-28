# Configuration

## Configuration categories

### Credentials (`shared/.env`)

Jira, SIEM, Telegram, Gemini, and VirusTotal credentials stay local in `shared/.env` (`0600` permissions). Dashboards display only `CONFIGURED` or `MISSING` without exposing secret values.

`shared/.env` is loaded **authoritatively** (`override=True`) over inherited shell, `tmux`, or `systemd --user` environment variables. Runtime `GEMINI_API_KEY` updates are hot-reloaded automatically, refreshing the Gemini client and resetting model rotation caches without stale-credential shadowing.

### Safe `GEMINI_API_KEY` rotation (hidden input & atomic `0600`)

In v5.33.3 / TUI v1.32.3, operators rotate `GEMINI_API_KEY` via **`[F] Feature Control Center`** or **`[6] Diagnostics` → `Gemini API & Model Center`** or CLI `python3 manager/socctl.py gemini set-key [--verify] [--restart-workers]` (`getpass` or `--stdin`; raw CLI key arguments are rejected). The manager enforces strict format checks, optionally verifies live API access (`--verify`) fail-closed prior to disk changes, writes `shared/.env` atomically (`fcntl.flock` + `chmod 0600` + `fsync` + `os.replace`) while preserving comments and other keys, triggers `resolve_live_gemini_api_key()` hot-reload, and appends `0600` audit entries storing only non-reversible 12-hex SHA-256 fingerprints (`secrets_disclosed: false`).

### Runtime & AI model rotation

Polling intervals, JQL scopes, timeouts, worker concurrency, Jira workflow state names, retention bounds, and tiered Gemini text-model rotation (prioritizing high-precision Pro / Gemini 4 reasoning models as primary and Gemini 3.x Flash / Flash-Lite models as automatic rate-limit or overload fallbacks).

### Feature control (`shared/control/feature_flags.json`)

Operating profiles, configured versus effective states, dependency cascades, revision numbers, configuration hashes, and append-only audit trails protected by atomic file locks.

## Operating profiles

- `FULL_AUTOMATION`: enables the full analysis pipeline plus `human_analysis_reconcile` automatic disposition closure (`playbook_engine` and `soc_learning_observer` remain opt-in `OFF` by default).
- `HUMAN_DISPOSITION_AUTO_RECONCILE`: reconciles analyst disposition statuses (`False Incident → Done` + SIEM closure) without invoking new AI analysis.
- `JIRA_INTAKE_ONLY`: runs Jira polling, assignment, status normalization, and Telegram intake alerts only.
- `PRIVACY_LOCAL_AI_ONLY`: executes SIEM retrieval, deterministic sanitization, Local AI residual checks, and the privacy gate with cloud AI disabled.
- `AI_ANALYSIS_NO_AUTO_ACTION`: runs AI analysis to assist analysts while keeping automatic closure disabled.
- `IDLE_NON_MUTATING`: keeps `SocMaster`, `Blue`/`Green` workers, and local read-only viewers online (`healthy`/`ready`) for live diagnostics and hot-reload while silencing all Jira, SIEM, Telegram, `playbook_engine`, `autofp`, and `reconcile` mutations (supporting one-step `resume` back to the prior active profile).
- `MAINTENANCE_SAFE_MODE`: disables all pipeline features during maintenance windows.
- `CUSTOM`: reflects individual feature toggles with automatic dependency enforcement.

## Configured versus effective

Configured represents the operator selection; Effective represents the active runtime state after dependency rules and safety policies are evaluated. Always review effective dependency reasons in the Feature & AI Dashboard after changing profiles or flags.
