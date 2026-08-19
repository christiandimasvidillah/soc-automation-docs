# Security Policy

Do not report credentials or sensitive operational data in public issues.

If a secret is found in this repository:

1. Revoke or rotate the affected credential immediately.
2. Remove the secret from the current branch and Git history.
3. Review GitHub Actions logs and release assets.
4. Record the incident through the approved internal security process.

Never upload `.env`, API keys, tokens, private keys, raw SIEM JSON, production ticket data, audit JSONL, SQLite databases, or internal-only packages.
