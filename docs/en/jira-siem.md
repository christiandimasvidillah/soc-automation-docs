---
title: "Jira & SIEM Integration"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Ticket lifecycle, evidence retrieval, identity binding, transitions, and partial recovery.</p>
<section><h2>Jira intake</h2><ol><li>Search using configured JQL.</li><li>Extract the issue key, summary, status, and assignee.</li><li>Assign the automation account when required.</li><li>Confirm the status is Open, L1, or Waiting.</li><li>Acquire a persistent processing lock.</li><li>Transition Open → L1 → Waiting, or L1 → Waiting.</li></ol></section>
<section><h2>SIEM evidence</h2><ol><li>Read the alert identifier from ticket context.</li><li>Query the alert and evidence.</li><li>Validate result count and alert identity.</li><li>Keep raw evidence inside the local trust boundary.</li><li>Pass evidence into the privacy pipeline.</li></ol></section>
<section><h2>Decision and action</h2><ul><li>Non-FP → keep Jira in Waiting and send Telegram.</li><li>Eligible FP → update the Jira workflow and close the SIEM alert only after every guardrail passes.</li><li>Blocker → require manual review.</li><li>Query or action error → write a failure audit and perform a targeted retry.</li></ul></section>
<section><h2>Partial state</h2><p>If Jira succeeds but the SIEM action fails, store a partial outcome, verify the live state, and retry only the SIEM component. Never repeat an action that already succeeded.</p></section>
