---
title: "Keamanan & Hardening"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Kontrol minimum untuk credential, AI boundary, action safety, audit, dan release distribution.</p>
<section><h2>Credential</h2><ul><li>Tidak disimpan di Git, docs publik, screenshot, logs, atau package.</li><li>Gunakan permission minimum.</li><li>Rotasi segera bila pernah terpublikasi.</li><li>Dashboard hanya menampilkan CONFIGURED atau MISSING.</li></ul></section>
<section><h2>Data handling</h2><ul><li>Raw SIEM tetap lokal.</li><li>Sanitizer deterministik berjalan sebelum external AI.</li><li>Local AI mendeteksi residual.</li><li>Privacy gate fail closed.</li><li>Audit menghindari secret dan raw payload.</li></ul></section>
<section><h2>Action safety</h2><ul><li>Identity binding dan live-state verification.</li><li>Allowlisted rule dan scope.</li><li>Blockers dan evidence completeness.</li><li>Rate limit dan circuit breaker.</li><li>Idempotency dan partial recovery.</li></ul></section>
<section><h2>Release safety</h2><ul><li>Explicit active-file allowlist.</li><li>Backup/legacy/source snapshot exclusion.</li><li>Production-state exclusion.</li><li>Fixture-aware secret validation.</li><li>Python compile, manifest, SHA256SUMS, dan ZIP integrity.</li></ul></section>
<div class="callout danger"><strong>Public portfolio boundary</strong><br/>Jangan publikasikan endpoint internal, tenant/account ID, JQL produksi, raw JSON, ticket nyata, operational allowlist, private key, token, atau database.</div>
