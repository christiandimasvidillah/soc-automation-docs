---
title: "Known Issues"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Batasan yang sengaja dicatat agar pengguna memahami scope public edition dan release.</p>
<section><h2>Public documentation edition</h2><p>Detail environment-specific disembunyikan. Gunakan konfigurasi dan runbook internal untuk endpoint, identity, allowlist, dan operational thresholds.</p></section>
<section><h2>Full Installer</h2><p>Ditujukan untuk instalasi baru. Jangan memasukkannya ke incremental Update Manager.</p></section>
<section><h2>Incremental update</h2><p>v5.27.0 dipublikasikan sebagai Full Installer. Mulai release berikutnya, Full Installer dan patch incremental akan disediakan bersama.</p></section>
<section><h2>AI dependency</h2><p>Availability provider dapat berubah. Selalu periksa effective state dan fail-closed behavior, bukan hanya configured state.</p></section>

## Diselesaikan pada v1.27.9

Launcher lama meng-hardcode `~/SOC-Automation`; root-aware launcher menyelesaikan custom-root installation.

## Diselesaikan pada v1.27.9

Launcher lama meng-hardcode `~/SOC-Automation`; root-aware launcher menyelesaikan custom-root installation.
