# Pengujian & Acceptance

## Functional & safety gates

Mencakup intake tiket, penguncian lintas-proses, ekstraksi dan penutupan alert SIEM, pipeline sanitasi privasi, deteksi residual Local AI, rotasi `GEMINI_API_KEY` input tersembunyi (`0600` atomik + hot-reload + audit sidik jari SHA-256), live Gemini model & quota readiness probe dengan redaksi rahasia, evaluasi *blockers-first* Playbook Engine, kebijakan skip field Jira pada `MANUAL REVIEW REQUIRED`, serta auto-close tiket berstatus `False Incident` dengan field Analysis Result kosong pada mode `FULL_AUTOMATION`.

## Release qualification & distribution gates (v5.33.3 | TUI v1.32.3)

- `python3 -m py_compile` seluruh modul aktif (`215` file): **PASS**
- `release_qualification_gate.py` (`22/22` pemeriksaan inti): **PASS**
- Active-source secret scan (`312` file): **PASS (`0` temuan)**
- Installer package secret scan (`SOC-Automation-v5.33.3-FULL-INSTALL.zip`, patch, & Manager/TUI): **PASS (`0` temuan)**
- Generated & extracted `install.py` compile: **PASS**
- Installed Manager/TUI v1.32.3 compile: **PASS**
- Custom-root installation simulation & isolated `soc-tui` launcher gate: **PASS**
- Internal `SHA256SUMS` & ZIP integrity verification: **PASS**
