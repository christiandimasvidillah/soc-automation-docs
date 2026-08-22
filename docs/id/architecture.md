---
title: "Arsitektur"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Hubungan control plane, data plane, persistent state, dan external integrations.</p>
<section><h2>Alur utama</h2><pre>Jira polling
  -&gt; eligibility + assignment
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
<section><h2>Control plane</h2><ul><li>SocMaster mengelola active slot, standby slot, dan worker lifecycle.</li><li>Manager/TUI menjalankan start, stop, update, rollback, diagnostics, viewer, maintenance, dan installer build.</li><li>Feature Control menyimpan profile, configured state, effective state, revision, dependency reason, dan config hash.</li><li>Service collectors membandingkan systemd, PID, process, tmux, port, dan state file.</li></ul></section>
<section><h2>Data plane</h2><ul><li>JiraClient: search, assignment, transitions, dan live-state validation.</li><li>SiemClient: evidence retrieval dan alert lifecycle action.</li><li>PrivacyManager: sanitization dan privacy decision.</li><li>TicketProcessor: orchestration enrichment, AI, policy, Jira, SIEM, Telegram, dan audit.</li><li>Auto-FP dan manual reconciler: action engines terpisah dengan mode dan guardrail.</li></ul></section>
<section><h2>Persistent state</h2><ul><li>shared/control: feature flags dan modes.</li><li>shared/logs: runtime dan service outputs.</li><li>shared/audit_logs: immutable decision dan maintenance records.</li><li>SQLite/ticket locks: attempts, processing, completion, failure, notification dedupe.</li><li>releases/<version> dan current symlink: versioned runtime dan atomic switch.</version></li></ul></section>
