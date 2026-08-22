---
title: "Security & Hardening"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Minimum controls for credentials, the AI boundary, action safety, audit, and release distribution.</p>
<section><h2>Credentials</h2><ul><li>Never store credentials in Git, public documentation, screenshots, logs, or packages.</li><li>Use minimum filesystem permissions.</li><li>Rotate a credential immediately if it was ever published.</li><li>Display only CONFIGURED or MISSING on dashboards.</li></ul></section>
<section><h2>Data handling</h2><ul><li>Raw SIEM evidence remains local.</li><li>Deterministic sanitization runs before external AI.</li><li>Local AI detects residual sensitive data.</li><li>The privacy gate fails closed.</li><li>Audit avoids secrets and raw payloads.</li></ul></section>
<section><h2>Action safety</h2><ul><li>Identity binding and live-state verification.</li><li>Allowlisted rules and scope.</li><li>Blockers and evidence completeness.</li><li>Rate limits and circuit breakers.</li><li>Idempotency and partial recovery.</li></ul></section>
<section><h2>Release safety</h2><ul><li>Explicit active-file allowlist.</li><li>Backup, legacy, and source-snapshot exclusion.</li><li>Production-state exclusion.</li><li>Fixture-aware secret validation.</li><li>Python compilation, manifests, SHA256SUMS, and ZIP integrity.</li></ul></section>
<div class="callout danger"><strong>Public portfolio boundary</strong><br/>Never publish internal endpoints, tenant or account IDs, production JQL, raw JSON, real ticket data, operational allowlists, private keys, tokens, or databases.</div>
