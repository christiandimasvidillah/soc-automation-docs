---
title: "Notifications & Viewers"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">When notifications are sent and how to interpret viewer status.</p>
<section><h2>Telegram events</h2><ul><li>Intake-only completed — SIEM and AI were skipped by policy.</li><li>Analysis completed — the assessment is available.</li><li>Manual review required — a blocker or failure occurred.</li><li>Action completed — Jira and SIEM were verified.</li><li>Operational alert — a service, circuit breaker, or repeated failure needs attention.</li></ul></section>
<section><h2>Status Viewer panels</h2><ul><li>Workers — role, state, PID, and health.</li><li>Feature &amp; AI — profile, provider, model, mode, and availability.</li><li>Service Health — state, PID, listener, and health.</li><li>Ticket Processing — current stage and duration.</li><li>History — retained completed and failed tickets.</li></ul></section>
<section><h2>Status semantics</h2><ul><li>RUNNING/ACTIVE/ALIVE/HEALTHY/LISTENING/OK — healthy.</li><li>READY/STANDBY/SHADOW/APPROVAL — safe state but not unrestricted action.</li><li>DEAD/FAILED/STOPPED/INACTIVE/UNAVAILABLE — operator action is required.</li><li>UNKNOWN — insufficient evidence; never treat it as healthy.</li></ul></section>
<section><h2>Documentation Viewer</h2><p>The local viewer contains the bilingual internal manual. GitHub Pages contains the public-safe portfolio edition. Every release must update both editions.</p></section>
