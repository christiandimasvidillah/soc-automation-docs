---
title: "Privacy, Local AI & Gemini"
---

<span class="eyebrow">SOC Automation Documentation</span>
<p class="lead">The data boundary and the responsibilities of every privacy-first AI layer.</p>
<section><h2>Deterministic sanitization</h2><p>Python removes or pseudonymizes sensitive fields and paths reproducibly, including credentials, tokens, secret blobs, identifiers, internal URLs, hostnames, IP addresses, and other policy-defined values.</p></section>
<section><h2>Local AI</h2><p>Local AI is an additional detector for residual sensitive data that deterministic rules may not catch. Local AI does not replace the sanitizer and does not make the final send or block decision.</p></section>
<section><h2>Privacy gate</h2><ul><li>Confirms that the residual count complies with policy.</li><li>Confirms valid schema and structure.</li><li>Confirms that prohibited secret patterns are absent.</li><li>Records a reason when the payload is blocked.</li><li>Prevents unsafe payloads from being sent to Gemini.</li></ul></section>
<section><h2>Gemini</h2><p>Gemini receives only payloads that have passed sanitization and the privacy gate. The Dashboard displays provider, model, mode, availability, and credential status without exposing the API key.</p></section>
<section><h2>Failure behavior</h2><ul><li>Sanitizer failure → stop and require manual review.</li><li>Local AI unavailable → follow the selected profile and policy; never assume the payload is safe.</li><li>Privacy gate blocked → no Gemini call.</li><li>Gemini failure → keep the ticket in Waiting and explain the failure through Telegram.</li><li>Invalid output schema → manual review.</li></ul></section>
