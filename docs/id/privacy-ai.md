# Privacy, Local AI, dan Gemini

## Brankas Keamanan 3-Zona (*Zero-Standing-Raw Vault* — v0.2.0)

- **Zone A (`shared/staging/raw_siem/`, `0700`)**: Lease staging sementara `.lease-{ticket}-{pid}-{ns}.raw.json` dibuat atomik melalui `O_CREAT | O_EXCL | O_WRONLY | O_NOFOLLOW` berizin `0600`, dan langsung ditimpa nol serta dihapus (`0` detik) pada blok `try/finally`. Penyapu otomatis (*startup* & berkala setiap `300 detik`) membersihkan lease yatim (*orphan crash sweep*).
- **Zone A-Q (`shared/staging/quarantine/`, `0700`/`0600`)**: Karantina ber-TTL ketat `24 jam` (`RAW_QUARANTINE_TTL_HOURS=24`, dapat disetel `0`) **khusus** bagi tiket yang diblokir *Fail-Closed Privacy Gate*; otomatis dihapus saat `retest` lulus atau TTL berakhir.
- **Zone B (`shared/audit_logs/sanitized/`, `0700`/`0600`)**: Menyimpan khusus `{ticket}_sanitized.json` (`safe_payload`) dan `{ticket}_signals.json` (`safe_intake_signals` bebas PII untuk Auto-FP, *sharing allowlist*, dan rekonsiliasi) tanpa pernah menulis `hash_audit_*.csv` *plaintext*.
- **Zone C (`shared/audit_logs/events/`, `0700`/`0600`)**: Menyimpan aliran kejadian operasional non-rahasia (`privacy_vault.jsonl` & `ticket_events.jsonl`).

## Local AI

Local AI hanya menemukan kategori dan dot-path data sensitif. Local AI tidak melakukan sanitasi dan tidak boleh menerima perintah untuk mengembalikan nilai asli.

## Deterministic sanitizer

Python menerapkan HMAC pseudonymization, structural rules, recursive redaction, controlled propagation, certificate/private-key blocking, dan residual scan.

## Privacy gate

Gemini hanya dipanggil jika `safe_for_ai=true`, residual count nol, dan audit berhasil ditulis. Kegagalan mana pun menghasilkan manual review.

## Output privacy

Keluaran AI diperiksa untuk credential, token, private key, raw identifier, dan format keputusan. Hanya output aman yang boleh menuju Jira atau Telegram.

## Mode OFF

Gemini OFF tidak boleh dianggap error. Local AI OFF tetap mengizinkan deterministic sanitizer jika profile mengizinkan. SIEM OFF membuat privacy/AI not applicable.
