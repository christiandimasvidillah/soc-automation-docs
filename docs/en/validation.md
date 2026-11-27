# Testing & Acceptance

## Functional & safety gates

Covers ticket intake, cross-process locking, SIEM alert extraction and closure, deterministic privacy sanitization, Local AI residual checks, hidden-input `GEMINI_API_KEY` rotation (`0600` atomic write + hot-reload + SHA-256 fingerprint audit), live Gemini model & quota readiness probing with secret redaction, *blockers-first* Playbook Engine evaluation, `MANUAL REVIEW REQUIRED` Jira field-skip enforcement, and `FULL_AUTOMATION` auto-closure of `False Incident` tickets with empty Analysis Result fields.

## Release qualification & distribution gates (v5.33.1 | TUI v1.32.1)

- `python3 -m py_compile` across all active modules (`215` files): **PASS**
- `release_qualification_gate.py` (`22/22` core checks): **PASS**
- Active-source secret scan (`302` files): **PASS (`0` findings)**
- Installer package secret scan (`SOC-Automation-v5.33.1-FULL-INSTALL.zip`, patch, & Manager/TUI): **PASS (`0` findings)**
- Generated & extracted `install.py` compile gates: **PASS**
- Installed Manager/TUI v1.32.1 compile gate: **PASS**
- Custom-root installation simulation & isolated `soc-tui` launcher gate: **PASS**
- Internal `SHA256SUMS` & ZIP integrity verification: **PASS**
