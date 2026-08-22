# Feature & AI Control Center

## Mengapa control center diperlukan

Service hidup tidak sama dengan fitur efektif aktif. Control Center memisahkan pilihan operator, dependency, provider availability, policy, dan effective state.

## Fitur utama

`jira_polling`, `siem_retrieval`, `privacy_sanitization`, `local_ai_detection`, `gemini_analysis`, `virustotal_enrichment`, `sharing_allowlist`, `telegram_notification`, `status_web_viewer`, dan `documentation_viewer`.

## Snapshot per tiket

Saat tiket mulai diproses, feature revision dan config hash disimpan. Perubahan profile berikutnya berlaku pada tiket baru; tiket in-flight mempertahankan snapshot awal untuk konsistensi audit.

## AI OFF flow

```text
Ticket found
→ assign
→ normalize Jira status
→ snapshot feature config
→ skip SIEM
→ skip privacy / Local AI / Gemini
→ send Telegram
→ mark intake-only result
```

## Safe switching

Periksa tiket in-flight, ubah profile, tinjau effective state, apply, uji satu tiket, dan periksa audit/config revision.
