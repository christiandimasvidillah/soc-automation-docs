# Jira dan SIEM

## Intake Jira

JQL mengembalikan tiket sesuai project/status. Assignee dinormalisasi ke automation account. Open melewati L1 Analysis lalu `Waiting for User Confirmation`; L1 menuju `Waiting for User Confirmation`; tiket di `Waiting for User Confirmation` dapat langsung diproses.

## Alert identity

Custom Alert ID adalah sumber otoritatif. Fallback terkontrol: alert link, named fields, lalu seluruh fields. Identity digunakan untuk SIEM fetch, audit binding, dan close verification.

## Kebijakan Penulisan Analysis Result Jira (v5.32.0)

- **Verdict `FALSE POSITIVE:` yang lolos penuh**: Hanya ketika keputusan berasal dari Sharing Allowlist, Automated Playbook Engine (cocok penuh, `confidence >= min_confidence`, tanpa blocker), atau Gemini, serta lulus `sanitize_ai_output()` dan `_classify_fp_decision()` tanpa bahasa ambigu, teks `FALSE POSITIVE:` ditulis ke custom field Analysis Result di Jira (`JIRA_ANALYSIS_RESULT_UPDATE = PASS`).
- **Verdict `MANUAL REVIEW REQUIRED:` (dari Playbook, AI, atau safety gate)**: Sistem **tidak menulis atau mengupdate** custom field Analysis Result di tiket Jira (`JIRA_ANALYSIS_RESULT_UPDATE = SKIPPED`, `MANUAL_REVIEW_REQUIRED_NO_JIRA_MUTATION`). Tiket dibiarkan bersih pada status `Waiting for User Confirmation`, sedangkan penjelasan analisis yang sudah melewati `sanitize_ai_output()` dikirimkan melalui notifikasi Telegram saja.

## SIEM close

Urutan wajib untuk False Positive terkonfirmasi: simpan Analysis Result Jira → transisi Jira `False Incident` → transisi Jira `Done` → tutup alert SIEM dengan reason `False Positive`. Bila transisi Jira gagal, SIEM tidak boleh ditutup.

## Partial state

Jika Jira selesai tetapi SIEM close gagal, tulis partial audit/recovery state dan retry terkontrol. Jangan mengulang Jira transition secara buta.
