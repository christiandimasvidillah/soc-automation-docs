# Keamanan dan Hardening

- Viewer bind hanya ke `127.0.0.1` dan menolak seluruh metode tulis HTTP.
- Gunakan header keamanan `Content-Security-Policy`, `X-Frame-Options`, `Cache-Control: no-store`, dan `X-Content-Type-Options: nosniff`.
- Secret disimpan di `shared/.env` berizin ketat (`0600`) dan dimuat secara otoritatif (`override=True`).
- Rotasi `GEMINI_API_KEY` wajib melalui input tersembunyi (`socctl.py gemini set-key` dengan `getpass`/`--stdin` atau prompt bermasking di TUI `1.32.0`); argumen CLI berisi key mentah ditolak agar tidak terekspos di tabel proses.
- Pembaruan `shared/.env` menggunakan penguncian `fcntl.flock`, validasi live opsional (`--verify`) secara fail-closed sebelum menulis ke disk, `chmod 0600`, `fsync`, dan `os.replace` atomik; audit rotasi (`shared/audit_logs/gemini_key_rotation_audit.jsonl`, `0600`) hanya menyimpan fingerprint SHA-256 12-hex (`secrets_disclosed: false`).
- Seluruh output diagnostik dan probe live melewati `redact_secrets()` untuk menyensor pola `AIza...`, `AQ....`, `gh[pousr]_...`, maupun pasangan `api_key=`/`token=`/`secret=`/`password=`/`authorization=`.
- **Isolasi Brankas 3-Zona (*Zero-Standing-Raw Vault*, `v0.2.0`)**: Payload JSON SIEM pra-sanitasi diproses di dalam lease eksklusif `Zone A` (`shared/staging/raw_siem/`, `0700`/`0600` `O_EXCL|O_NOFOLLOW`) dan ditimpa nol serta dihapus `0` detik pada blok `try/finally` (ditambah *startup & periodic orphan crash sweep* setiap `300s`). Karantina `Zone A-Q` (`shared/staging/quarantine/`, `0700`/`0600`, TTL `24 jam`) hanya aktif saat *Fail-Closed Privacy Gate* memblokir tiket; penulisan `hash_audit_*.csv` *plaintext* dihentikan permanen; dan TUI/modul hilir hanya mengakses `Zone B` (`shared/audit_logs/sanitized/`) & `Zone C` (`shared/audit_logs/events/`).
- Audit tersanitasi dan database persistent berada di direktori `shared/`.
- Paket update dan full installer memvalidasi path safety, SHA-256 checksum, identitas aplikasi, minimum version, dan secret scan fail-closed (`0` temuan).
- Jangan pernah menyalin output perintah yang mengandung secret mentah ke tiket, repositori, atau chat.
- Gunakan prinsip *least privilege* untuk kredensial Jira, SIEM, Telegram, Gemini, dan VirusTotal, serta tinjau retensi dan backup secara berkala.
