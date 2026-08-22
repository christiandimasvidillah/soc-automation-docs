---
title: "Daily Operations"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Startup, monitoring, mode changes, and shutdown checklists.</p>
<section><h2>Startup checklist</h2><ol><li>Open the TUI and verify the version.</li><li>Select Start ALL.</li><li>Select Manual False-Incident and Background Auto-FP modes.</li><li>Check the master and active worker.</li><li>Check service states and modes.</li><li>Check AI providers, models, and the feature profile.</li><li>Open Web Viewer when needed.</li></ol></section>
<section><h2>Routine monitoring</h2><ul><li>Live ticket count and oldest duration.</li><li>Pending workers and in-flight locks.</li><li>Last polling time and circuit-breaker state.</li><li>Provider availability and last failure.</li><li>Telegram delivery failures.</li><li>Disk usage, logs, database integrity, and retention.</li></ul></section>
<section><h2>Changing modes</h2><p>Use the TUI, review effective configuration, and record the revision. Do not edit state files manually except during emergency recovery.</p></section>
<section><h2>Graceful Stop ALL</h2><ol><li>Preserve the current modes before stopping.</li><li>Set action engines to DISABLED.</li><li>Stop user services.</li><li>Request SocMaster drain and stop.</li><li>Verify PIDs and inactive state.</li><li>Write a maintenance-audit record.</li></ol></section>
