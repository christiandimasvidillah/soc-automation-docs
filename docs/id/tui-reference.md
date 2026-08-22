---
title: "Referensi TUI"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Penjelasan setiap menu, efeknya, kapan digunakan, dan hasil yang diharapkan.</p>
<section><h2>Dashboard</h2><p>Menampilkan runtime, TUI version, active slot, master, worker, PID, role, health, SQLite integrity, service status, feature profile, Local AI, Gemini, viewer, dan live ticket. Hijau berarti healthy/active/alive; kuning berarti standby/shadow/ready; merah berarti failed/dead/inactive; UNKNOWN berarti data tidak cukup.</p></section>
<section><h2>Runtime Control</h2><ul><li>Live ticket processing — auto-refresh ticket dan stage yang sedang berjalan.</li><li>Reconcile ghost tickets — menyelaraskan state lokal dengan live Jira.</li><li>Ticket observability — queue, attempts, duration, failure, dan stuck state.</li><li>Ticket history — completed dan failed results yang dipertahankan.</li><li>Restart workers — restart slot secara terkontrol.</li><li>Start ALL — memulai runtime dan service dengan mode pilihan.</li><li>Graceful Stop runtime — drain master/worker tanpa service lain.</li><li>Graceful Stop ALL — disable mode, stop service, drain runtime, verify inactive, dan audit.</li></ul></section>
<section><h2>Update Manager</h2><ul><li>Inspect package dan manifest.</li><li>Verify SHA-256.</li><li>Maintenance readiness gate.</li><li>Dry-run patch tanpa perubahan file.</li><li>Transactional apply runtime patch.</li><li>Apply Manager/TUI update.</li><li>Deployment/release status.</li><li>Rollback previous atau target version.</li></ul></section>
<section><h2>Audit Viewer</h2><p>Membaca audit secara read-only dari path yang dibatasi. Gunakan Summary untuk pemeriksaan umum dan Full JSON hanya ketika perlu melihat detail teknis.</p></section>
<section><h2>Log Viewer</h2><p>Fokus pada timestamp, component, ticket key, stage, error code, fingerprint, retry, transition, dan recovery. Jangan menyalin secret atau raw evidence ke tempat publik.</p></section>
<section><h2>Diagnostics</h2><ul><li>System health dan filesystem.</li><li>Configuration preflight.</li><li>Privacy regression dan sanitizer diagnostic.</li><li>Local AI endpoint/model/schema.</li><li>Runtime health dan readiness.</li><li>Backup verification.</li><li>Auto-FP/manual reconciliation diagnostic.</li><li>Release qualification.</li></ul></section>
<section><h2>Viewer Services</h2><p>Start, stop, restart, status, dan URL untuk Status Viewer dan Documentation Viewer. Viewer lokal harus tetap bind ke loopback.</p></section>
<section><h2>Maintenance</h2><ul><li>Cleanup dan retention.</li><li>Sharing allowlist.</li><li>Ticket reprocess dan live reconciliation.</li><li>Secret scan dan Safe Full Installer build.</li><li>Backup verification.</li><li>Compile/test utilities.</li></ul></section>
<section><h2>Feature Control Center</h2><p>Menampilkan configured/effective state, profile, revision, dependency reason, Local AI, Gemini, dan kontrol fitur individual.</p></section>
