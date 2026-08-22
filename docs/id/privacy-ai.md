# Privasi, Local AI & Gemini

## Lapisan privacy pipeline

### 1. Sanitasi deterministik

Python membersihkan credential, token, secret blob, hostname, internal URL, IP, identity, dan path sensitif sesuai schema/policy.

### 2. Local AI residual detection

Local AI mencari residual yang tidak tertangkap rule. Local AI tidak melakukan sanitasi utama dan tidak menentukan izin external sharing sendirian.

### 3. Privacy gate

Memeriksa residual, schema, secret pattern, allowed paths, model output, dan policy. Gate gagal berarti tidak ada Gemini call.

### 4. Gemini

Menerima hanya payload sanitized yang lolos gate. Model, provider, availability, dan configured state dapat ditampilkan; API key tidak boleh ditampilkan.

## Failure behavior

- Sanitizer gagal → stop dan manual review.
- Local AI unavailable → ikuti profile/policy; jangan anggap aman.
- Privacy gate blocked → no external AI call.
- Gemini gagal/schema invalid → tiket tetap aman dan manual review.
- Audit mencatat reason tanpa raw secret.
