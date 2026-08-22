---
title: "Auto-FP & Rekonsiliasi"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Mode action engine, candidate binding, dan guardrail sebelum auto-close.</p>
<section><h2>Background Auto-FP modes</h2><ul><li>DISABLED — tidak memproses action.</li><li>SHADOW — evaluasi dan audit tanpa perubahan Jira/SIEM.</li><li>APPROVAL — membutuhkan persetujuan operator.</li><li>LIMITED — action aktif dengan scope dan rate limit.</li><li>GLOBAL — semua candidate eligible dalam configured scope.</li></ul></section>
<section><h2>Candidate binding</h2><ul><li>Ticket key</li><li>Alert UUID</li><li>Raw evidence SHA-256</li><li>Rule identity</li><li>Created dan expiry timestamp</li><li>Config revision</li><li>Verdict dan blockers</li><li>Attempt serta idempotency state</li></ul></section>
<section><h2>Action gate</h2><ol><li>Pastikan candidate belum expired.</li><li>Bandingkan raw hash dan alert UUID.</li><li>Verifikasi Jira assignee dan live status.</li><li>Periksa allowlist, rule scope, risk, dan evidence.</li><li>Periksa circuit breaker dan rate limit.</li><li>Jalankan Jira action dan verifikasi.</li><li>Jalankan SIEM action dan verifikasi.</li><li>Tulis audit immutable.</li></ol></section>
<section><h2>Manual False-Incident</h2><p>Reconciler memproses tiket yang ditandai False Incident secara manual. Identity dan assignee harus sesuai; partial failure disimpan agar recovery hanya mengulang bagian gagal.</p></section>
