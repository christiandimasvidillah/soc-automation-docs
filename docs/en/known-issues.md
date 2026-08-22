---
title: "Known Issues"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">Known limitations of the public edition and release scope.</p>
<section><h2>Public documentation edition</h2><p>Environment-specific details are intentionally omitted. Use internal configuration and runbooks for endpoints, identities, allowlists, and operational thresholds.</p></section>
<section><h2>Full Installer</h2><p>The Full Installer is for new installations. Do not process it through incremental Update Manager.</p></section>
<section><h2>Incremental update</h2><p>v5.27.0 is published as a Full Installer. Starting with the next release, both a Full Installer and an incremental patch will be published.</p></section>
<section><h2>AI dependency</h2><p>Provider availability can change. Always inspect effective state and fail-closed behavior, not only configured state.</p></section>

## Resolved in v1.27.9

The previous launcher hard-coded `~/SOC-Automation`; the root-aware launcher resolves custom-root installations.

## Resolved in v1.27.9

The previous launcher hard-coded `~/SOC-Automation`; the root-aware launcher resolves custom-root installations.
