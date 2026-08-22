---
title: "Notifikasi & Viewer"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Kapan notifikasi dikirim dan cara membaca status pada viewer.</p>
<section><h2>Telegram events</h2><ul><li>Intake-only completed — SIEM/AI dilewati policy.</li><li>Analysis completed — assessment tersedia.</li><li>Manual review required — blocker atau failure.</li><li>Action completed — Jira/SIEM sudah diverifikasi.</li><li>Operational alert — service, circuit breaker, atau repeated failure.</li></ul></section>
<section><h2>Status Viewer panels</h2><ul><li>Workers — role, state, PID, health.</li><li>Feature &amp; AI — profile, provider, model, mode, availability.</li><li>Service Health — state, PID, listener, health.</li><li>Ticket Processing — current stage dan duration.</li><li>History — retained completed/failed tickets.</li></ul></section>
<section><h2>Status semantics</h2><ul><li>RUNNING/ACTIVE/ALIVE/HEALTHY/LISTENING/OK — sehat.</li><li>READY/STANDBY/SHADOW/APPROVAL — aman tetapi bukan full action.</li><li>DEAD/FAILED/STOPPED/INACTIVE/UNAVAILABLE — membutuhkan tindakan.</li><li>UNKNOWN — data tidak cukup; jangan dianggap healthy.</li></ul></section>
<section><h2>Documentation Viewer</h2><p>Viewer lokal memuat manual bilingual internal. GitHub Pages memuat public-safe portfolio edition. Setiap release harus memperbarui keduanya.</p></section>
