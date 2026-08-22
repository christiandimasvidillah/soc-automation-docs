---
title: "Troubleshooting"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Symptoms, likely causes, verification steps, and the narrowest recovery action.</p>
<section><h2>Ticket is not processed</h2><ul><li>JQL returns no ticket.</li><li>jira_polling is effectively OFF.</li><li>The worker is standby.</li><li>A ticket lock is still active.</li><li>Jira status is outside Open, L1, or Waiting.</li><li>The circuit breaker is open.</li></ul></section>
<section><h2>Ticket is Waiting but AI is not called</h2><ul><li>The profile is JIRA_INTAKE_ONLY.</li><li>SIEM retrieval is effectively OFF.</li><li>Local AI or Gemini is disabled or blocked.</li><li>The privacy gate blocked the payload.</li><li>The provider is unavailable.</li><li>Processing failed and requires manual review.</li></ul></section>
<section><h2>UNKNOWN mode</h2><p>Check the state file, JSON schema, permissions, service output, and collector. UNKNOWN means the collector cannot prove the mode; it does not mean the state is safe.</p></section>
<section><h2>Missing PID</h2><p>Compare systemd MainPID, tmux and process trees, process search, PID files, and listening ports. Clean stale PIDs only through the approved utility.</p></section>
<section><h2>Package rejected</h2><p>Confirm application identity, package type, version, minimum_version, file list, and checksums.</p></section>
<section><h2>Checksum mismatch</h2><p>Do not install. Confirm that the ZIP and checksum file are the matching pair and that the filename was not changed after checksum generation.</p></section>

## Launcher searches for `.venv` under the wrong root

Use TUI v1.27.9 or newer, verify `.installation-root`, and use `manager/soc-tui --root <root>`.

## Launcher searches for `.venv` under the wrong root

Use TUI v1.27.9 or newer, verify `.installation-root`, and use `manager/soc-tui --root <root>`.
