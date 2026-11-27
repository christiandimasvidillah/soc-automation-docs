# Testing & Acceptance

## Functional & safety gates

Covers ticket intake, cross-process locking, SIEM alert extraction and closure, deterministic privacy sanitization, Local AI residual checks, tiered Gemini rotation and `shared/.env` hot-reload, *blockers-first* Playbook Engine evaluation, `MANUAL REVIEW REQUIRED` Jira field-skip enforcement, and `FULL_AUTOMATION` auto-closure of `False Incident` tickets with empty Analysis Result fields.

## Release qualification & distribution gates (v5.32.0 | TUI v1.31.0)

- `python3 -m py_compile` across all active modules: **PASS**
- `release_qualification_gate.py` (`22/22` core checks): **PASS**
- Active-source secret scan (`292` files): **PASS (`0` findings)**
- Installer package secret scan (`SOC-Automation-v5.32.0-FULL-INSTALL.zip`): **PASS (`0` findings)**
- Generated & extracted `install.py` compile gates: **PASS**
- Installed Manager/TUI v1.31.0 compile gate: **PASS**
- Custom-root installation simulation & isolated `soc-tui` launcher gate: **PASS**
- Internal `SHA256SUMS` & ZIP integrity verification: **PASS**
