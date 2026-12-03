# Gambaran Sistem

## Tujuan

SOC Automation (**v0.6.0** · `epoch: 2` · *Gemini · Antigravity Edition* · *Architected by Dimas Vidillah Christian*) mempercepat intake dan triage tiket Jira, menghubungkan alert SIEM, membersihkan data sensitif melalui brankas **Zero-Standing-Raw**, mengevaluasi **Automated Playbook Engine** serta **Cloud Collaboration Allowlist** (`cloud_collab_allowlist`) untuk penutupan False Positive hemat token, menjalankan analisis AI (Gemini) yang dikontrol beserta rotasi `GEMINI_API_KEY` tersembunyi & live model/quota probe, mengirim notifikasi Telegram bertopik (`TELEGRAM_TOPIC_*`) yang aman, serta menjalankan Auto-FP berbasis policy.

## Komponen utama

- Jira sebagai sumber tiket dan workflow (`JIRA_DOMAIN` dan `JIRA_PROJECT_KEY` wajib dari `shared/.env`).
- Elastic/Kibana sebagai sumber alert SIEM (`SIEM_API_BASE_URL` wajib dari `shared/.env`).
- Python deterministic sanitizer & **Zero-Standing-Raw Vault** sebagai pengendali privacy utama (`safe_payload`).
- Local AI sebagai penemu lokasi data sensitif, bukan sanitizer.
- **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) dan **`cloud_collab_allowlist.py`** (*Google Workspace Drive* & *SharePoint/OneDrive*) untuk evaluasi deterministik hemat token pada `safe_payload` dengan mekanisme *blockers-first* (fail-closed) dan `confidence_score`.
- Gemini sebagai analis fallback atas JSON yang sudah lolos privacy gate, dilengkapi `gemini_key_manager.py` untuk rotasi key `0600` atomik dan probe kesiapan model live.
- SQLite sebagai lease, retry, cooldown, completion, dan idempotency store.
- SocMaster dan worker blue/green pada sesi `tmux` `soc-antigravity` sebagai runtime berdaya pulih.
- **Modular 7-Hub Control TUI `0.6.0` (`soc_automation/tui/`)** dengan *Persistent Telemetry Header*, **All-in-One Config Center (`0600`)**, *Error Inspector + Sanitized `clip.exe` Copy*, *Storage Lifecycle*, serta generator shortcut Windows `scripts/install_windows_launcher.ps1`.
- Status Web Viewer (`127.0.0.1:8765`) sebagai read-only visibility plane lokal, serta portal resmi GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`) untuk dokumentasi operasional dwibahasa.

## Hasil akhir per tiket

- **False Positive eksplisit dan aman (Playbook, Cloud Collab Allowlist, atau AI)**: Pemanggilan Gemini dilewati apabila Playbook aktif cocok penuh (`confidence >= min_confidence`, default `0.90`, tanpa blocker) dan lolos `_classify_fp_decision()`. Verdict `FALSE POSITIVE:` ditulis ke custom field Analysis Result Jira, tiket ditransisikan `False Incident → Done`, alert SIEM ditutup, dan notifikasi Telegram dikirim.
- **`MANUAL REVIEW REQUIRED` (dari Playbook, AI, kebijakan fitur, atau penolakan safety gate)**: Sistem **tidak menulis/mengupdate** custom field Analysis Result di Jira, membiarkan tiket tetap berstatus `Waiting for User Confirmation`, dan mengirimkan penjelasan tersanitasi melalui notifikasi Telegram saja.
- **AI/SIEM OFF (Intake-only)**: Intake selesai, tiket tetap di `Waiting for User Confirmation`, notifikasi Telegram terkirim tanpa pengambilan raw SIEM maupun pemanggilan AI.
