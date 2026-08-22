---
title: "Auto-FP & Reconciliation"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Action-engine modes, candidate binding, and guardrails before automatic closure.</p>
<section><h2>Background Auto-FP modes</h2><ul><li>DISABLED — performs no actions.</li><li>SHADOW — evaluates and audits without changing Jira or SIEM.</li><li>APPROVAL — requires an operator approval.</li><li>LIMITED — enables actions with constrained scope and rate limits.</li><li>GLOBAL — processes all eligible candidates within configured scope.</li></ul></section>
<section><h2>Candidate binding</h2><ul><li>Ticket key</li><li>Alert UUID</li><li>Raw-evidence SHA-256</li><li>Rule identity</li><li>Creation and expiry timestamps</li><li>Configuration revision</li><li>Verdict and blockers</li><li>Attempt and idempotency state</li></ul></section>
<section><h2>Action gate</h2><ol><li>Confirm the candidate has not expired.</li><li>Compare the raw hash and alert UUID.</li><li>Verify Jira assignee and live status.</li><li>Check allowlists, rule scope, risk, and evidence.</li><li>Check the circuit breaker and rate limit.</li><li>Perform and verify the Jira action.</li><li>Perform and verify the SIEM action.</li><li>Write an immutable audit record.</li></ol></section>
<section><h2>Manual False-Incident</h2><p>The reconciler processes tickets that were manually marked as False Incident. Identity and assignee must match; partial failures are retained so recovery repeats only the failed component.</p></section>
