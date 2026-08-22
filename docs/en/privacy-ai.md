# Privacy, Local AI & Gemini

## Privacy pipeline layers

### 1. Deterministic sanitization

Python removes or pseudonymizes credentials, tokens, secret blobs, hostnames, internal URLs, IP addresses, identities, and sensitive paths according to schema and policy.

### 2. Local AI residual detection

Local AI searches for residuals missed by deterministic rules. Local AI does not replace the sanitizer or independently authorize external sharing.

### 3. Privacy gate

The gate checks residuals, schemas, secret patterns, allowed paths, model outputs, and policy. Gate failure means no Gemini call.

### 4. Gemini

Gemini receives only sanitized payloads that pass the gate. Provider/model/availability may be shown; API keys must not be displayed.

## Failure behavior

Sanitizer failure stops processing; unavailable Local AI follows profile/policy; blocked privacy gates prevent external calls; Gemini/schema failures lead to safe manual review; audit records reasons without raw secrets.
