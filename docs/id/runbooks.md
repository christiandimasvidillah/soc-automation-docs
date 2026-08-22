# Runbook Operasional

## AI provider unavailable

Pilih `JIRA_INTAKE_ONLY` atau `PRIVACY_LOCAL_AI_ONLY`, pastikan Telegram tersedia, uji no-external-call, pulihkan provider, lalu kembalikan profile secara terkontrol.

## Circuit breaker open

Hentikan perubahan, identifikasi fingerprint, periksa Jira/JQL/schema/provider, perbaiki root cause, tunggu cooldown/recovery resmi, dan verifikasi recovery event.

## Partial Jira/SIEM

Set action ke SHADOW/DISABLED, verifikasi live states, identifikasi komponen sukses, retry bagian gagal saja, lalu audit final state.

## Viewer failure

Periksa service, PID, process, listener, port, dan HTTP response. Restart melalui TUI dan lakukan hard refresh.

## Package failure

Jangan apply berulang. Periksa identity, type, version, minimum version, file list, checksum, compile output, staging, dan dry-run. Rollback bila `current` sudah berubah tetapi health gagal.
