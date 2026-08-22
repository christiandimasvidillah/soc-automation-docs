# Konfigurasi

## Kategori konfigurasi

### Secrets

Jira, SIEM, Telegram, Gemini, VirusTotal, dan credential lain hanya disimpan lokal. Dashboard hanya boleh menunjukkan `CONFIGURED` atau `MISSING`.

### Runtime

Polling interval, JQL, timeout, retry, worker count, status names, paths, retention, dan thresholds.

### Feature control

Profile, configured flags, effective state, revision, dependency reason, dan config hash.

### Action policy

Mode Auto-FP/manual reconciliation, allowlist, rule scope, evidence requirement, TTL, rate limit, dan circuit breaker.

## Operating profiles

- `FULL_AUTOMATION`: pipeline penuh sesuai action mode.
- `JIRA_INTAKE_ONLY`: Jira Waiting + Telegram; SIEM/AI dilewati.
- `PRIVACY_LOCAL_AI_ONLY`: privacy processing lokal tanpa Gemini.
- `AI_ANALYSIS_NO_AUTO_ACTION`: analysis aktif, action diblokir atau SHADOW.
- `MAINTENANCE_SAFE_MODE`: intake/action dibatasi selama maintenance.
- `CUSTOM`: konfigurasi individual yang tetap melalui dependency validation.

## Configured vs effective

Configured adalah pilihan operator. Effective adalah hasil setelah profile, dependencies, provider availability, dan policy. Jangan menyimpulkan fitur aktif hanya karena service berjalan.

## Prosedur perubahan aman

1. Periksa ticket in-flight.
2. Pilih profile atau feature melalui TUI.
3. Tinjau effective preview dan blocker.
4. Apply lalu catat revision/config hash.
5. Verifikasi Dashboard dan Viewer.
6. Uji satu polling cycle.
7. Rollback konfigurasi bila hasil tidak sesuai.
