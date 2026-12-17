# Gambaran Sistem

## Tujuan

SOC Automation (**v1.4.1** · `epoch: 2` · *General Availability / GA* · *Gemini · Antigravity Edition* · *Architected by Dimas Vidillah Christian*) mempercepat intake dan triage tiket Jira (dengan perlindungan strict assignee guard Opsi A di jalur intake, disposition, dan Auto-FP), menghubungkan alert SIEM, membersihkan data sensitif melalui brankas **Zero-Standing-Raw**, mengevaluasi **Playbook Engine, Autonomous Non-AI Miner & Jira FP Backfill (`auto_miner.py`, `jira_fp_backfill.py`, `soc-playbook-miner.service`)** serta **Cloud Collaboration Allowlist** (`cloud_collab_allowlist`) untuk penutupan False Positive hemat kuota API, menjalankan analisis AI (Gemini) yang dikontrol beserta auto-quarantine `404` 24 jam (`shared/gemini_model_quarantine.json`, `0600`), rotasi `GEMINI_API_KEY` tersembunyi & live model/quota probe, mengirim notifikasi & persetujuan interaktif **Telegram (`TELEGRAM_TOPIC_*`, `TELEGRAM_APPROVER_USER_IDS`, dan Remote Control Panel `soc-control-bot` dengan toggle `jira_assignee_takeover`)** yang aman, serta menyajikan **SIEM Security Operations Console lokal (`127.0.0.1:8765`, pure read-only)**.

## Komponen utama

- Jira sebagai sumber tiket dan workflow (`JIRA_DOMAIN` dan `JIRA_PROJECT_KEY` wajib dari `shared/.env`).
- Elastic/Kibana sebagai sumber alert SIEM (`SIEM_API_BASE_URL` wajib dari `shared/.env`).
- Python deterministic sanitizer & **Zero-Standing-Raw Vault** sebagai pengendali privacy utama (`safe_payload`).
- Local AI sebagai penemu lokasi data sensitif, bukan sanitizer.
- **Automated Playbook Engine** (`playbook_engine.py`, `playbook_manager.py`) dan **`cloud_collab_allowlist.py`** (*Google Workspace Drive* & *SharePoint/OneDrive*) untuk evaluasi deterministik hemat token pada `safe_payload` dengan mekanisme *blockers-first* (fail-closed) dan `confidence_score`.
- Gemini sebagai analis fallback atas JSON yang sudah lolos privacy gate, dilengkapi `gemini_key_manager.py` untuk rotasi key `0600` atomik, probe kesiapan model live, serta auto-quarantine 24 jam persisten (`shared/gemini_model_quarantine.json`, `0600`) untuk model `404`/`NOT_FOUND`.
- SQLite sebagai lease, retry, cooldown, completion, dan idempotency store.
- SocMaster dan worker blue/green pada sesi `tmux` `soc-antigravity` sebagai runtime berdaya pulih.
- **Anti-Lag Split-Pane 7-Hub Control TUI `1.4.1` (`soc_automation/tui/`)** dengan *Persistent Telemetry Header* (`TUI v1.4.1 | Runtime v...`), cache TTL `7.5s`, **All-in-One Config Center (`0600`)**, *Error Inspector + Sanitized `clip.exe` Copy*, *Storage Lifecycle*, stdlib `.env` fallback tanpa `python-dotenv`, serta generator shortcut Windows `scripts/install_windows_launcher.ps1`.
- **SIEM Security Operations Console Lokal (`127.0.0.1:8765`)** bertema obsidian gelap (*full-viewport* 6 view dengan *Left Rail* berlabel `Console v1.4.1 | Runtime ...`, resolusi `viewer_static` lokal-pertama, *Global Query/Time Bar*, grafik SVG 12-kolom, tabel ber-pagination `15/25/50`, *Right Flyout Inspector*, strictly read-only `0-write` ke `SOC_ROOT`) dan portal resmi GitHub Pages (`https://christiandimasvidillah.github.io/soc-automation-docs/`).

## Hasil akhir per tiket

- **False Positive eksplisit dan aman (Playbook, Cloud Collab Allowlist, atau AI)**: Pemanggilan Gemini dilewati apabila Playbook aktif cocok penuh (`confidence >= min_confidence`, default `0.90`, tanpa blocker) dan lolos `_classify_fp_decision()`. Verdict `FALSE POSITIVE:` ditulis ke custom field Analysis Result Jira, tiket ditransisikan `False Incident → Done`, alert SIEM ditutup, dan notifikasi Telegram dikirim.
- **`MANUAL REVIEW REQUIRED` (dari Playbook, AI, kebijakan fitur, atau penolakan safety gate)**: Sistem **tidak menulis/mengupdate** custom field Analysis Result di Jira, membiarkan tiket tetap berstatus `Waiting for User Confirmation`, dan mengirimkan penjelasan tersanitasi melalui notifikasi Telegram saja.
- **AI/SIEM OFF (Intake-only)**: Intake selesai, tiket tetap di `Waiting for User Confirmation`, notifikasi Telegram terkirim tanpa pengambilan raw SIEM maupun pemanggilan AI.
