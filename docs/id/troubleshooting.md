---
title: "Troubleshooting"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Gejala, kemungkinan penyebab, pemeriksaan, dan recovery yang paling sempit.</p>
<section><h2>Tiket tidak diproses</h2><ul><li>JQL tidak mengembalikan tiket.</li><li>jira_polling effective OFF.</li><li>Worker standby.</li><li>Ticket lock masih aktif.</li><li>Status Jira di luar Open/L1/Waiting.</li><li>Circuit breaker open.</li></ul></section>
<section><h2>Tiket Waiting tetapi tidak ada AI</h2><ul><li>Profile JIRA_INTAKE_ONLY.</li><li>SIEM retrieval effective OFF.</li><li>Local AI atau Gemini disabled/blocked.</li><li>Privacy gate blocked.</li><li>Provider unavailable.</li><li>Processing failed dan memerlukan manual review.</li></ul></section>
<section><h2>Mode UNKNOWN</h2><p>Periksa state file, JSON schema, permission, service output, dan collector. UNKNOWN berarti collector tidak dapat membuktikan mode, bukan berarti aman.</p></section>
<section><h2>PID hilang</h2><p>Bandingkan systemd MainPID, tmux/process tree, process search, PID file, dan listener. Bersihkan stale PID hanya melalui utility resmi.</p></section>
<section><h2>Package ditolak</h2><p>Pastikan application identity, package type, version, minimum_version, file list, dan checksum benar.</p></section>
<section><h2>Checksum mismatch</h2><p>Jangan install. Pastikan file dan .sha256 adalah pasangan yang sama dan nama file tidak diubah setelah checksum dibuat.</p></section>

## Launcher mencari `.venv` pada root yang salah

Pastikan TUI v1.27.9 atau lebih baru, periksa `.installation-root`, lalu gunakan `manager/soc-tui --root <root>`.

## Launcher mencari `.venv` pada root yang salah

Pastikan TUI v1.27.9 atau lebih baru, periksa `.installation-root`, lalu gunakan `manager/soc-tui --root <root>`.
