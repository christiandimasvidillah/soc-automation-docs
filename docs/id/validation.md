# Pengujian & Acceptance

## Functional & safety gates

Mencakup intake tiket, penguncian lintas-proses, ekstraksi dan penutupan alert SIEM, pipeline sanitasi privasi, deteksi residual Local AI, rotasi model Gemini dan pemuatan ulang kredensial `shared/.env`, evaluasi *blockers-first* Playbook Engine, kebijakan skip field Jira pada `MANUAL REVIEW REQUIRED`, serta auto-close tiket berstatus `False Incident` dengan field Analysis Result kosong pada mode `FULL_AUTOMATION`.

## Release qualification & distribution gates (v5.32.0 | TUI v1.31.0)

- `python3 -m py_compile` seluruh modul aktif: **PASS**
- `release_qualification_gate.py` (`22/22` pemeriksaan inti): **PASS**
- Active-source secret scan (`292` file): **PASS (`0` temuan)**
- Installer package secret scan (`SOC-Automation-v5.32.0-FULL-INSTALL.zip`): **PASS (`0` temuan)**
- Generated & extracted `install.py` compile: **PASS**
- Installed Manager/TUI v1.31.0 compile: **PASS**
- Custom-root installation simulation & isolated `soc-tui` launcher gate: **PASS**
- Internal `SHA256SUMS` & ZIP integrity verification: **PASS**
