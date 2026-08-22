---
title: "Architecture"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">The relationship between the control plane, data plane, persistent state, and external integrations.</p>
<section><h2>Primary flow</h2><pre>Jira polling
  -&gt; eligibility and assignment
  -&gt; persistent ticket lock
  -&gt; feature snapshot
     -&gt; JIRA_INTAKE_ONLY: Waiting + Telegram
     -&gt; FULL: SIEM evidence
              -&gt; deterministic sanitization
              -&gt; Local AI residual detection
              -&gt; privacy gate
              -&gt; Gemini analysis
              -&gt; policy decision
              -&gt; Jira / SIEM / Telegram
  -&gt; audit + history + health</pre></section>
<section><h2>Control plane</h2><ul><li>SocMaster manages the active slot, standby slot, and worker lifecycle.</li><li>The Manager/TUI controls startup, shutdown, updates, rollback, diagnostics, viewers, maintenance, and installer builds.</li><li>Feature Control stores profiles, configured states, effective states, revisions, dependency reasons, and configuration hashes.</li><li>Service collectors compare systemd state, PIDs, processes, tmux sessions, listening ports, and state files.</li></ul></section>
<section><h2>Data plane</h2><ul><li>JiraClient handles search, assignment, transitions, and live-state validation.</li><li>SiemClient retrieves evidence and performs alert-lifecycle actions.</li><li>PrivacyManager performs sanitization and produces the privacy decision.</li><li>TicketProcessor orchestrates enrichment, AI, policy, Jira, SIEM, Telegram, and audit.</li><li>Auto-FP and the manual reconciler are separate action engines with independent modes and guardrails.</li></ul></section>
<section><h2>Persistent state</h2><ul><li>shared/control contains feature flags and modes.</li><li>shared/logs contains runtime and service output.</li><li>shared/audit_logs contains immutable decision and maintenance records.</li><li>SQLite and ticket locks store attempts, processing, completion, failure, and notification deduplication.</li><li>releases/<version> and the current symlink provide versioned runtime activation and atomic switching.</version></li></ul></section>
