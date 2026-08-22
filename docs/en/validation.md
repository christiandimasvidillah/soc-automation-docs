---
title: "Testing & Acceptance"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Gates that must pass before a release is considered stable.</p>
<section><h2>Functional</h2><ul><li>Ticket intake and workflow.</li><li>Locking, idempotency, and retry.</li><li>SIEM retrieval.</li><li>Privacy pipeline.</li><li>Telegram.</li><li>Manual reconciliation and Auto-FP.</li><li>Viewers and TUI.</li></ul></section>
<section><h2>Safety</h2><ul><li>No-action testing in SHADOW.</li><li>No-SIEM and no-AI testing in JIRA_INTAKE_ONLY.</li><li>Privacy residual blocker.</li><li>Wrong UUID, hash mismatch, and candidate expiry.</li><li>Circuit breakers and rate limits.</li></ul></section>
<section><h2>Distribution</h2><ul><li>Active-source scan.</li><li>Installer scan.</li><li>Secret findings equal zero.</li><li>Synthetic fixtures explicitly recorded.</li><li>All payload files compile.</li><li>Internal SHA256SUMS passes.</li><li>Manifest integrity passes.</li><li>External checksum passes.</li><li>ZIP integrity passes.</li><li>Installation simulation passes.</li></ul></section>
<section><h2>v5.27.0 SHA-256</h2><pre>8c07e00097fd0758c95a9cc59ed249a874dc74055026302663dcc2915359cb71</pre></section>

## Custom-root acceptance

Test the default root, custom root, metadata, environment override, explicit `--root`, and effective-root error messages.

## Custom-root acceptance

Test the default root, custom root, metadata, environment override, explicit `--root`, and effective-root error messages.
