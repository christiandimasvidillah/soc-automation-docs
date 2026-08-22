---
title: "Integrasi Jira & SIEM"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Ticket lifecycle, evidence retrieval, identity binding, transition, dan partial recovery.</p>
<section><h2>Jira intake</h2><ol><li>Search menggunakan configured JQL.</li><li>Ekstrak key, summary, status, dan assignee.</li><li>Assign ke automation account bila perlu.</li><li>Pastikan status termasuk Open, L1, atau Waiting.</li><li>Acquire persistent processing lock.</li><li>Transisikan Open → L1 → Waiting atau L1 → Waiting.</li></ol></section>
<section><h2>SIEM evidence</h2><ol><li>Ambil alert identifier dari ticket context.</li><li>Query alert/evidence.</li><li>Validasi result count dan identity.</li><li>Jaga raw evidence di boundary lokal.</li><li>Masukkan evidence ke privacy pipeline.</li></ol></section>
<section><h2>Decision dan action</h2><ul><li>Non-FP → Jira tetap Waiting dan Telegram dikirim.</li><li>Eligible FP → workflow Jira dan SIEM close setelah guardrail.</li><li>Blocker → manual review.</li><li>Query/action error → audit failure dan retry terarah.</li></ul></section>
<section><h2>Partial state</h2><p>Jika Jira berhasil tetapi SIEM gagal, simpan partial outcome, verifikasi live state, dan retry komponen SIEM saja. Jangan mengulang action yang sudah berhasil.</p></section>
