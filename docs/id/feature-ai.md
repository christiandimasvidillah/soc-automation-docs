---
title: "Feature & AI Control Center"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Cara mengubah capability automation tanpa membuat pipeline yang kontradiktif.</p>
<section><h2>Mengapa diperlukan</h2><p>Service yang hidup belum tentu berarti fitur dipakai. Control Center memisahkan configured state, dependency, provider availability, dan effective state.</p></section>
<section><h2>Feature individual</h2><ul><li>jira_polling — pencarian tiket baru.</li><li>siem_retrieval — pengambilan raw evidence.</li><li>privacy_sanitization — sanitasi sebelum external AI.</li><li>local_ai_detection — deteksi residual sensitive data.</li><li>gemini_analysis — external AI analysis.</li><li>virustotal_enrichment — threat intelligence.</li><li>sharing_allowlist — approved external-sharing context.</li><li>telegram_notification — notifikasi.</li><li>status_web_viewer dan documentation_viewer — viewer services.</li></ul></section>
<section><h2>AI OFF flow</h2><pre>Ticket found
 -&gt; assign automation account
 -&gt; Open/L1 -&gt; Waiting for User Confirmation
 -&gt; snapshot feature config
 -&gt; skip SIEM retrieval
 -&gt; skip privacy / Local AI / Gemini
 -&gt; send Telegram
 -&gt; mark intake-only complete</pre></section>
<section><h2>Safe switching</h2><ol><li>Periksa tiket in-flight.</li><li>Ubah profile dari TUI.</li><li>Tinjau effective result.</li><li>Pastikan tiket baru memakai revision baru.</li><li>Tiket yang sudah berjalan tetap memakai snapshot awal.</li><li>Periksa audit setelah satu polling cycle.</li></ol></section>
