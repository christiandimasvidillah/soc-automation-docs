---
title: "Installation"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">A guided new installation using the verified Full Installer.</p>
<section><h2>Prerequisites</h2><ul><li>Linux or WSL with Python 3, venv support, unzip, and required outbound connectivity.</li><li>A dedicated non-root automation user.</li><li>Disk capacity for releases, the virtual environment, databases, logs, audit, and backups.</li><li>Jira, SIEM, Telegram, Gemini, and optional VirusTotal credentials.</li><li>A Local AI endpoint and model when Local AI is enabled.</li></ul></section>
<section><h2>1. Verify the download</h2><pre>sha256sum -c SOC-Automation-v5.27.0-FULL-INSTALL.zip.sha256
unzip -t SOC-Automation-v5.27.0-FULL-INSTALL.zip</pre><div class="callout warning"><strong>Checksum verification failed</strong><br/>Do not continue. Delete the file, download it again from the official release, and verify the asset name and checksum.</div></section>
<section><h2>2. Extract and install</h2><pre>unzip SOC-Automation-v5.27.0-FULL-INSTALL.zip
cd SOC-Automation-v5.27.0-FULL-INSTALL
python3 install.py</pre><p>To use a custom installation root:</p><pre>python3 install.py --root /path/to/SOC-Automation</pre></section>
<section><h2>3. What the installer does</h2><ol><li>Creates the releases, manager, and shared directories.</li><li>Reads VERSION from the runtime payload.</li><li>Copies the runtime into releases/<version>.</version></li><li>Copies control-plane files into manager.</li><li>Creates the current symlink atomically.</li><li>Creates a Python virtual environment.</li><li>Installs runtime requirements.</li></ol></section>
<section><h2>4. Local configuration</h2><ol><li>Use config/env.example as the variable reference.</li><li>Enter credentials locally; never commit or share the production configuration file.</li><li>Restrict permissions on sensitive files.</li><li>Run configuration preflight.</li><li>Verify Local AI and Gemini providers and models.</li><li>Run privacy regression tests.</li></ol></section>
<section><h2>5. Commissioning</h2><ol><li>Start action engines in SHADOW mode.</li><li>Test a benign ticket that should complete successfully.</li><li>Test a blocker ticket that must stop for manual review.</li><li>Verify Telegram, Jira transitions, SIEM behavior, audit, and history.</li><li>Increase the action mode gradually only after acceptance criteria pass.</li></ol></section>
<section><h2>Resulting structure</h2><pre>~/SOC-Automation/
├── current -&gt; releases/5.27.0
├── releases/5.27.0/
├── manager/
├── shared/
└── .venv/</pre></section>

## Custom root and root-aware launcher

Starting with Manager/TUI v1.27.9, the installer persists the effective root in `.installation-root`. The launcher resolves the root from `--root`, `SOC_AUTOMATION_ROOT`, installation metadata, or its own location.

## Custom root and root-aware launcher

Starting with Manager/TUI v1.27.9, the installer persists the effective root in `.installation-root`. The launcher resolves the root from `--root`, `SOC_AUTOMATION_ROOT`, installation metadata, or its own location.
