# Privacy, Playbooks & AI

## Privacy pipeline layers

### 1. Deterministic sanitization

Python deterministic sanitizers redact credentials, tokens, private key blobs, internal hostnames, internal URLs, IP addresses, user identities, and sensitive paths using consistent pseudonyms.

### 2. Local AI residual detection

Local AI inspects structured payloads locally to catch residual sensitive strings without replacing deterministic sanitization.

### 3. Fail-closed privacy gate

Validates zero residual exposure before downstream evaluation. If the privacy gate blocks a payload, both Playbook auto-closure and external Gemini calls are halted immediately.

### 4. Automated Playbook Engine & Gemini

- **Playbook Engine**: Evaluates strictly sanitized `safe_payload` structures; candidate mining (`generate-candidates`) reads exclusively `*_sanitized.json` files and rejects `*_raw.json`, `.env`, and database files.
- **Tiered Gemini Rotation**: Selects verified text `generateContent` models (excluding non-text audio/image/TTS modalities), prioritizing Pro / Gemini 4 reasoning models first and latest Flash models as fallbacks, with automatic `shared/.env` API key hot-reload.
- **Output Privacy Gate**: Every outgoing summary passes through `sanitize_ai_output()` prior to Jira updates or Telegram notifications.
