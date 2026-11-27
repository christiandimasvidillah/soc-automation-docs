# Privasi, Playbook & AI

## Lapisan perlindungan privasi

### 1. Sanitasi deterministik

Sanitizer Python membersihkan kredensial, token, blok kunci privat, hostname internal, URL internal, alamat IP, identitas pengguna, dan path sensitif menggunakan tokenisasi konsisten.

### 2. Deteksi residual Local AI

Local AI memindai struktur payload lokal untuk mendeteksi residual sensitif yang tidak tertangkap pola statis tanpa menggantikan peran sanitizer deterministik.

### 3. Privacy gate (fail-closed)

Memvalidasi ketiadaan residual sensitif sebelum analisis lanjutan. Bila privacy gate memblokir payload, baik Playbook auto-close maupun pemanggilan Gemini dihentikan sepenuhnya.

### 4. Automated Playbook Engine & Gemini

- **Playbook Engine**: Hanya membaca `safe_payload` hasil sanitasi; penambangan kandidat aturan (`generate-candidates`) hanya membaca file `*_sanitized.json` dan menolak keras `*_raw.json`, `.env`, maupun file database.
- **Rotasi Model Gemini**: Menggunakan model analisis teks berjenjang (menyaring modalitas non-teks seperti audio/gambar/TTS) dengan prioritas model reasoning kelas Pro/Gemini 4 sebagai utama dan Flash terbaru sebagai cadangan, dilengkapi hot-reload kredensial dari `shared/.env`.
- **Output Privacy Gate**: Seluruh teks keputusan wajib melewati `sanitize_ai_output()` sebelum dikirim ke Jira maupun Telegram.
