---
title: "Feature & AI Control"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">How to change automation capabilities without creating contradictory pipelines.</p>
<section><h2>Why it is required</h2><p>A running service does not necessarily mean the feature is in use. Feature Control Center separates configured state, dependency state, provider availability, and effective state.</p></section>
<section><h2>Individual features</h2><ul><li>jira_polling — searches for new tickets.</li><li>siem_retrieval — retrieves raw evidence.</li><li>privacy_sanitization — sanitizes evidence before external AI.</li><li>local_ai_detection — detects residual sensitive data.</li><li>gemini_analysis — performs external AI analysis.</li><li>virustotal_enrichment — performs threat-intelligence enrichment.</li><li>sharing_allowlist — controls approved external-sharing context.</li><li>telegram_notification — sends notifications.</li><li>status_web_viewer and documentation_viewer — control viewer services.</li></ul></section>
<section><h2>AI OFF flow</h2><pre>Ticket found
 -&gt; assign automation account
 -&gt; Open/L1 -&gt; Waiting for User Confirmation
 -&gt; snapshot feature configuration
 -&gt; skip SIEM retrieval
 -&gt; skip privacy / Local AI / Gemini
 -&gt; send Telegram
 -&gt; mark intake-only complete</pre></section>
<section><h2>Safe switching</h2><ol><li>Check in-flight tickets.</li><li>Change the profile through the TUI.</li><li>Review the effective result.</li><li>Ensure new tickets use the new revision.</li><li>Allow already-running tickets to retain their original snapshot.</li><li>Review audit after one polling cycle.</li></ol></section>
