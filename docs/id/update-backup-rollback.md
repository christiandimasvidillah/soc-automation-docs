---
title: "Update, Backup & Rollback"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Full Installer untuk pengguna baru; incremental patch untuk instalasi existing.</p>
<section><h2>Incremental patch</h2><ol><li>Unduh patch dan checksum.</li><li>Verifikasi SHA-256.</li><li>Jalankan maintenance readiness.</li><li>Inspect manifest, version, dan minimum_version.</li><li>Dry-run; tidak boleh mengubah file.</li><li>Apply transactional release.</li><li>Verifikasi runtime, worker, viewer, docs, dan feature state.</li></ol></section>
<section><h2>Full Installer</h2><p>Build ulang setiap stable release dari TUI setelah runtime terbaru aktif. Full Installer dan patch incremental memiliki fungsi berbeda dan sebaiknya sama-sama tersedia.</p></section>
<section><h2>Backup</h2><ul><li>Backup persistent shared state sebelum perubahan besar.</li><li>Jangan masukkan backup ke public release.</li><li>Verifikasi backup dapat dibaca dan checksum cocok.</li><li>Catat timestamp, version, encryption, dan retention.</li></ul></section>
<section><h2>Rollback</h2><ol><li>Pause action engine bila perlu.</li><li>Pilih rollback previous atau target dari TUI.</li><li>Switch current secara atomik.</li><li>Restart dan verify runtime.</li><li>Periksa schema/config compatibility.</li><li>Catat reason dan outcome.</li></ol></section>
