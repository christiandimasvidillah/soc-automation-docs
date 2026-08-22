---
title: "Runbook Operasional"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Langkah terarah untuk incident operasional yang umum.</p>
<section><h2>AI provider unavailable</h2><ol><li>Periksa provider/model/status di Dashboard.</li><li>Periksa endpoint dan credential configured tanpa mencetak secret.</li><li>Pilih JIRA_INTAKE_ONLY atau PRIVACY_LOCAL_AI_ONLY.</li><li>Pastikan Telegram ON.</li><li>Uji satu tiket dan verifikasi tidak ada external AI call.</li><li>Pulihkan provider lalu kembalikan profile.</li></ol></section>
<section><h2>Intake circuit breaker open</h2><ol><li>Hentikan perubahan konfigurasi.</li><li>Buka operational alert dan fingerprint.</li><li>Periksa Jira connectivity, JQL, dan schema.</li><li>Perbaiki root cause.</li><li>Tunggu cooldown atau gunakan recovery resmi.</li><li>Pastikan INTAKE_RECOVERED tercatat.</li></ol></section>
<section><h2>Partial Jira/SIEM</h2><ol><li>Set Auto-FP SHADOW atau DISABLED.</li><li>Periksa live Jira dan SIEM state.</li><li>Identifikasi komponen yang sudah berhasil.</li><li>Retry bagian gagal saja.</li><li>Verifikasi final state dan audit.</li></ol></section>
<section><h2>Viewer failure</h2><ol><li>Periksa service, PID, process, dan port.</li><li>Restart viewer dari TUI.</li><li>Hard refresh browser.</li><li>Pisahkan frontend error dari HTTP/API error.</li></ol></section>
<section><h2>Package/release failure</h2><ol><li>Jangan apply berulang kali.</li><li>Periksa manifest identity, minimum version, path, checksum, dan compile output.</li><li>Gunakan staging dan dry-run.</li><li>Rollback bila current sudah berubah tetapi health gagal.</li></ol></section>
