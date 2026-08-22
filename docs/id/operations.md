---
title: "Operasi Harian"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Checklist startup, monitoring, perubahan mode, dan shutdown.</p>
<section><h2>Startup checklist</h2><ol><li>Buka TUI dan periksa version.</li><li>Pilih Start ALL.</li><li>Pilih mode Manual False-Incident dan Background Auto-FP.</li><li>Periksa master dan active worker.</li><li>Periksa service state dan mode.</li><li>Periksa AI provider/model serta feature profile.</li><li>Buka Web Viewer bila diperlukan.</li></ol></section>
<section><h2>Monitoring berkala</h2><ul><li>Live ticket count dan oldest duration.</li><li>Pending workers dan in-flight locks.</li><li>Last poll dan circuit breaker.</li><li>Provider availability dan last failure.</li><li>Telegram failures.</li><li>Disk usage, logs, database integrity, dan retention.</li></ul></section>
<section><h2>Perubahan mode</h2><p>Gunakan TUI, periksa effective configuration, dan catat revision. Jangan mengedit state file secara manual kecuali recovery darurat.</p></section>
<section><h2>Graceful Stop ALL</h2><ol><li>Simpan mode sebelum stop.</li><li>Set action engines DISABLED.</li><li>Stop user services.</li><li>Request SocMaster drain/stop.</li><li>Verifikasi PID dan state inactive.</li><li>Tulis maintenance audit.</li></ol></section>
