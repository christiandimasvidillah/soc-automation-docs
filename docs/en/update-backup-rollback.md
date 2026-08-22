---
title: "Update, Backup & Rollback"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">A Full Installer for new users and incremental patches for existing installations.</p>
<section><h2>Incremental patch</h2><ol><li>Download the patch and checksum.</li><li>Verify SHA-256.</li><li>Run maintenance readiness.</li><li>Inspect the manifest, version, and minimum_version.</li><li>Run a dry run; it must not modify files.</li><li>Apply the release transactionally.</li><li>Verify runtime, workers, viewers, documentation, and feature state.</li></ol></section>
<section><h2>Full Installer</h2><p>Rebuild the Full Installer from the TUI for every stable release after the latest runtime is active. The Full Installer and incremental patch serve different purposes and should both be available.</p></section>
<section><h2>Backup</h2><ul><li>Back up persistent shared state before major changes.</li><li>Never include backups in a public release.</li><li>Confirm the backup is readable and its checksum matches.</li><li>Record timestamp, version, encryption, and retention.</li></ul></section>
<section><h2>Rollback</h2><ol><li>Pause action engines if necessary.</li><li>Select previous-version or target-version rollback from the TUI.</li><li>Switch current atomically.</li><li>Restart and verify the runtime.</li><li>Check schema and configuration compatibility.</li><li>Record the reason and outcome.</li></ol></section>
