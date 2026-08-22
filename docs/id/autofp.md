# Auto-FP & Rekonsiliasi

## Mode Background Auto-FP

- `DISABLED`: tidak melakukan evaluasi/action.
- `SHADOW`: evaluasi dan audit tanpa perubahan.
- `APPROVAL`: membutuhkan persetujuan operator.
- `LIMITED`: action pada scope dan rate limit terbatas.
- `GLOBAL`: seluruh candidate eligible dalam configured scope.

## Candidate binding

Ticket key, alert UUID, raw evidence SHA-256, rule identity, timestamps, TTL, config revision, verdict, blockers, attempts, dan idempotency state.

## Action gate

1. Candidate belum expired.
2. Alert UUID dan raw hash cocok.
3. Jira assignee/status sesuai.
4. Allowlist, rule scope, risk, dan evidence lengkap.
5. Circuit breaker/rate limit mengizinkan.
6. Jalankan dan verifikasi Jira action.
7. Jalankan dan verifikasi SIEM action.
8. Tulis immutable audit.

## Manual reconciliation

Memproses tiket yang ditandai False Incident secara manual. Partial failure disimpan agar recovery hanya mengulang komponen gagal.
