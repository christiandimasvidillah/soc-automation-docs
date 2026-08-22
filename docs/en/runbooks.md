---
title: "Operational Runbooks"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Directed procedures for common operational incidents.</p>
<section><h2>AI provider unavailable</h2><ol><li>Check provider, model, and status on the Dashboard.</li><li>Check endpoint and configured credentials without printing secrets.</li><li>Select JIRA_INTAKE_ONLY or PRIVACY_LOCAL_AI_ONLY.</li><li>Keep Telegram enabled.</li><li>Test one ticket and confirm there is no external AI call.</li><li>Restore the provider and then restore the prior profile.</li></ol></section>
<section><h2>Intake circuit breaker open</h2><ol><li>Stop making configuration changes.</li><li>Open the operational alert and error fingerprint.</li><li>Check Jira connectivity, JQL, and schema.</li><li>Correct the root cause.</li><li>Wait for cooldown or use the approved recovery workflow.</li><li>Confirm that INTAKE_RECOVERED is recorded.</li></ol></section>
<section><h2>Partial Jira/SIEM state</h2><ol><li>Set Auto-FP to SHADOW or DISABLED.</li><li>Check live Jira and SIEM state.</li><li>Identify the component that already succeeded.</li><li>Retry only the failed component.</li><li>Verify final state and audit.</li></ol></section>
<section><h2>Viewer failure</h2><ol><li>Check service state, PID, process, and listening port.</li><li>Restart the viewer through the TUI.</li><li>Hard-refresh the browser.</li><li>Separate frontend errors from HTTP or API errors.</li></ol></section>
<section><h2>Package or release failure</h2><ol><li>Do not repeatedly apply the package.</li><li>Check manifest identity, minimum version, paths, checksums, and compilation output.</li><li>Use staging and dry-run results.</li><li>Roll back if current changed but health verification failed.</li></ol></section>
