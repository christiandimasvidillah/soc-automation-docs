---
title: "Privasi, Local AI & Gemini"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Boundary data dan tanggung jawab setiap lapisan privacy-first AI.</p>
<section><h2>Sanitasi deterministik</h2><p>Python membersihkan atau memseudonimkan field/path sensitif secara reproducible: credential, token, secret blob, identifier, internal URL, hostname, IP, dan nilai lain sesuai policy.</p></section>
<section><h2>Local AI</h2><p>Local AI adalah detector tambahan untuk menemukan residual yang tidak tertangkap rule deterministik. Local AI tidak menggantikan sanitizer dan tidak menentukan send/no-send sendirian.</p></section>
<section><h2>Privacy gate</h2><ul><li>Memastikan residual count sesuai policy.</li><li>Memastikan schema dan struktur valid.</li><li>Memastikan tidak ada secret pattern terlarang.</li><li>Mencatat reason bila diblokir.</li><li>Mencegah payload unsafe dikirim ke Gemini.</li></ul></section>
<section><h2>Gemini</h2><p>Gemini menerima hanya payload yang telah lolos sanitasi dan privacy gate. Dashboard menampilkan provider, model, mode, availability, dan credential configured tanpa menampilkan API key.</p></section>
<section><h2>Failure behavior</h2><ul><li>Sanitizer gagal → stop dan manual review.</li><li>Local AI unavailable → ikuti profile/policy; jangan otomatis menganggap aman.</li><li>Privacy gate blocked → tidak ada Gemini call.</li><li>Gemini gagal → tiket tetap Waiting dan Telegram menjelaskan failure.</li><li>Output schema invalid → manual review.</li></ul></section>
