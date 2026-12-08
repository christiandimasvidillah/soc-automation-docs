# Auto-FP, Playbook Engine, dan Manual Reconciliation

## Automated Playbook Engine (Token-Saving False Positive Finalization)

Mulai Release **5.32.0** (*Gemini · Antigravity Upgrade*), pipeline mendukung evaluasi Playbook deterministik sebelum memanggil Gemini:

- **Input Aman**: Hanya mengevaluasi `safe_payload` yang telah lulus `PrivacyManager` (tidak pernah membaca raw SIEM JSON).
- **Urutan Evaluasi Fail-Closed**:
  1. Memastikan feature flag `playbook_engine` efektif (`ON`) dan Playbook berstatus `ACTIVE` (`enabled=true`, belum kedaluwarsa, lulus validasi skema).
  2. Mencocokkan `kibana.alert.rule.name` (dengan fallback aman ke `summary` tiket bila nama rule ter-tokenisasi).
  3. Mengevaluasi `blockers` terlebih dahulu — bila ada satu saja blocker terpicu atau error evaluasi blocker, tiket langsung ditolak dari auto-close (dan mencegah auto-close meskipun AI fallback mengembalikan `FALSE POSITIVE:`).
  4. Memeriksa seluruh kondisi wajib `conditions.all_of` serta kondisi pendukung `supporting`, lalu menghitung `confidence_score`.
  5. Hanya bila seluruh `all_of` terpenuhi, `confidence_score >= min_confidence` (default `0.90`, batas minimum keras `0.80`), dan verdict lulus `validate_analysis_result()`, `sanitize_ai_output()`, serta `_classify_fp_decision()`, maka pemanggilan Gemini dilewati (`TOKEN_SAVING_PLAYBOOK_MATCH`), `FALSE POSITIVE:` ditulis ke Analysis Result Jira, tiket ditransisikan `False Incident → Done`, dan alert SIEM ditutup.
- **Tidak Memenuhi Syarat**: Bila rule tidak cocok, kondisi belum lengkap, confidence rendah, atau ada blocker, tiket tidak dipaksa ke `False Incident`/`Done` dan tetap berada di `Waiting for User Confirmation` apabila hasil akhirnya `MANUAL REVIEW REQUIRED`.
- **Penyimpanan Atomik & Kandidat**: Disimpan di `shared/playbooks/playbooks.json` menggunakan `fcntl.flock` + atomic replace (`0600`), disertai audit di `shared/audit_logs/playbook_changes.jsonl` dan `playbook_executions.jsonl`. Generator kandidat menambang field teknis stabil dari `*_sanitized.json` dan menyimpannya sebagai `CANDIDATE` (`enabled=false`) hingga di-`approve` secara eksplisit.
- **Pattern Mining 100% Non-AI (`v0.8.0` · `soc_automation/playbooks/pattern_miner.py`)**: Mendukung penggalian pola berulang dan rekomendasi penanganan deterministik tanpa panggilan Gemini/LLM (`socctl.py playbook mine-patterns` / `recommend`) berbasis signature, frekuensi Zone B, sinyal risiko lokal, dan disposisi tervalidasi (`STATUS_ASSIGNEE_CONFIRMED`), dengan seluruh safety gate *fail-closed* tetap terjaga.
- **Autonomous Playbook Miner, Jira FP Backfill & Approval via Telegram (`v1.0.6` · `soc-playbook-miner.service`)**: Layanan latar terjadwal setiap `30 menit` (`PLAYBOOK_MINER_INTERVAL_SECONDS=1800`, minimal `10` FP terkonfirmasi via `PLAYBOOK_MINER_MIN_FP`) melakukan sinkronisasi label FP & pengambilan/sanitasi *Zero-Standing-Raw* tautan SIEM dari Jira (`jira_fp_backfill.py`, batch `PLAYBOOK_MINER_JIRA_BACKFILL_BATCH=50`, default Non-AI `PLAYBOOK_MINER_AI_ASSIST=false`) lalu verifikasi adversarial 5-lapisan (`0` konflik Valid Incident level tiket & level rule di `human_analysis_reconcile.sqlite3`, `0` *collateral blocker veto*, dukungan `allow_system_signed` ber-kunci vendor + executable non-user-writable serta penguncian ganda user+host `twg-upkeep.vbs`, dan penolakan severity `high`/`critical` maupun field ter-tokenisasi `TERM_...`). Kandidat tersimpan di `PENDING_APPROVAL` (`enabled=false`, **tidak pernah auto-aktif**) dan dikirimkan ke topik Telegram (`TELEGRAM_TOPIC_PLAYBOOK_APPROVAL` atau *fallback* `TELEGRAM_TOPIC_AUTO_CLOSE`) dengan tombol inline **Aktifkan** (promosi atomik + backup `0600`), **Ulas Lagi** (status `REVIEW` + evaluasi ulang bertingkat), dan **Tolak** (status `REJECTED` + *suppression* permanen di `shared/playbook_approval.sqlite3` `0600` yang juga memuat tabel `jira_fp_backfill`). Seluruh tombol wajib lolos pengecekan *fail-closed* `TELEGRAM_APPROVER_USER_IDS` (`shared/.env`, *hot-reload*) dan poller tunggal ber-`flock` (`shared/control/telegram_getupdates.lock`).

## SMB evidence

Rule yang didukung adalah Rare SMB Connection to the Internet. Correlation harus terikat host, process entity, source, destination port, rule, dan time window. Scoped fan-out destination dianalisis sebagai satu cluster.

## No-observed-success

Eligible hanya jika tidak ada established, authentication, transfer, atau success evidence; VT cluster bersih; serta tidak ada high-risk host/user atau high/critical alert blocker.

## Controlled Auto-FP

Memerlukan kill switch, project scope, eligible policy, dan rate limit per jam/hari. Dry-run menghasilkan `WOULD_APPLY` tanpa mutasi.

## Background Auto-FP

Mode DISABLED, SHADOW, APPROVAL, LIMITED, GLOBAL. Candidate memiliki ticket/evidence binding, TTL, hash, alert UUID, dan idempotency key. Circuit breaker membatasi kegagalan berulang.

## Manual False-Incident

Scope: project CSOC, status False Incident, current user/assignee. Validasi analysis, raw audit, identity, status, lalu Jira Done dan SIEM close. Partial failure masuk recovery flow.
