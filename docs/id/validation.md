---
title: "Pengujian & Acceptance"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Gate yang harus lulus sebelum release dianggap stabil.</p>
<section><h2>Functional</h2><ul><li>Ticket intake dan workflow.</li><li>Lock, idempotency, retry.</li><li>SIEM retrieval.</li><li>Privacy pipeline.</li><li>Telegram.</li><li>Manual reconciliation dan Auto-FP.</li><li>Viewer dan TUI.</li></ul></section>
<section><h2>Safety</h2><ul><li>No-action saat SHADOW.</li><li>No-SIEM/no-AI saat JIRA_INTAKE_ONLY.</li><li>Privacy residual blocker.</li><li>Wrong UUID/hash/candidate expiry.</li><li>Circuit breaker dan rate limit.</li></ul></section>
<section><h2>Distribution</h2><ul><li>Active source scan.</li><li>Installer scan.</li><li>Secret findings = 0.</li><li>Synthetic fixture dicatat eksplisit.</li><li>Compile seluruh payload.</li><li>Internal SHA256SUMS.</li><li>Manifest integrity.</li><li>External checksum.</li><li>ZIP integrity.</li><li>Installation simulation.</li></ul></section>
<section><h2>v5.27.0 SHA-256</h2><pre>8c07e00097fd0758c95a9cc59ed249a874dc74055026302663dcc2915359cb71</pre></section>

## Acceptance custom root

Uji default root, custom root, metadata, environment override, explicit `--root`, dan pesan error effective root.

## Acceptance custom root

Uji default root, custom root, metadata, environment override, explicit `--root`, dan pesan error effective root.
