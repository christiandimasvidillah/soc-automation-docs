---
title: "Instalasi Lengkap"
---

<span class="eyebrow">Dokumentasi SOC Automation</span>
<p class="lead">Panduan instalasi baru dari Full Installer yang sudah lolos release gates.</p>
<section><h2>Prasyarat</h2><ul><li>Linux atau WSL, Python 3, venv, unzip, dan akses outbound yang diperlukan.</li><li>User non-root khusus automation.</li><li>Ruang disk untuk releases, virtualenv, database, logs, audit, dan backup.</li><li>Credential Jira, SIEM, Telegram, Gemini, dan VirusTotal bila digunakan.</li><li>Local AI endpoint dan model bila fitur Local AI diaktifkan.</li></ul></section>
<section><h2>1. Verifikasi download</h2><pre>sha256sum -c SOC-Automation-v5.27.0-FULL-INSTALL.zip.sha256
unzip -t SOC-Automation-v5.27.0-FULL-INSTALL.zip</pre><div class="callout warning"><strong>Checksum gagal</strong><br/>Jangan lanjutkan. Hapus file, unduh ulang dari release resmi, lalu verifikasi nama asset dan checksum.</div></section>
<section><h2>2. Ekstrak dan instal</h2><pre>unzip SOC-Automation-v5.27.0-FULL-INSTALL.zip
cd SOC-Automation-v5.27.0-FULL-INSTALL
python3 install.py</pre><p>Root kustom:</p><pre>python3 install.py --root /path/to/SOC-Automation</pre></section>
<section><h2>3. Apa yang dilakukan installer</h2><ol><li>Membuat releases, manager, dan shared.</li><li>Membaca VERSION dari payload release.</li><li>Menyalin runtime ke releases/<version>.</version></li><li>Menyalin control-plane files ke manager.</li><li>Membuat current symlink secara atomik.</li><li>Membuat Python virtual environment.</li><li>Memasang requirements runtime.</li></ol></section>
<section><h2>4. Konfigurasi lokal</h2><ol><li>Gunakan config/env.example sebagai daftar variabel.</li><li>Isi credential secara lokal; jangan commit atau membagikan file tersebut.</li><li>Batasi permission file sensitif.</li><li>Jalankan configuration preflight.</li><li>Verifikasi provider/model Local AI dan Gemini.</li><li>Jalankan privacy regression.</li></ol></section>
<section><h2>5. Commissioning</h2><ol><li>Start action engines pada SHADOW.</li><li>Uji tiket benign yang seharusnya lolos.</li><li>Uji tiket blocker yang harus berhenti di manual review.</li><li>Verifikasi Telegram, Jira transition, SIEM behavior, audit, dan history.</li><li>Naikkan mode secara bertahap hanya setelah acceptance criteria lulus.</li></ol></section>
<section><h2>Hasil instalasi</h2><pre>~/SOC-Automation/
├── current -&gt; releases/5.27.0
├── releases/5.27.0/
├── manager/
├── shared/
└── .venv/</pre></section>

## Custom root dan launcher root-aware

Mulai Manager/TUI v1.27.9, installer menyimpan root aktual pada `.installation-root`. Launcher menentukan root dari `--root`, `SOC_AUTOMATION_ROOT`, metadata instalasi, atau lokasinya sendiri.

## Custom root dan launcher root-aware

Mulai Manager/TUI v1.27.9, installer menyimpan root aktual pada `.installation-root`. Launcher menentukan root dari `--root`, `SOC_AUTOMATION_ROOT`, metadata instalasi, atau lokasinya sendiri.
