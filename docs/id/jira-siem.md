# Integrasi Jira & SIEM

## Jira intake

1. Jalankan search menggunakan configured JQL.
2. Ekstrak ticket key, status, assignee, summary, dan alert context.
3. Assign ke automation account bila perlu.
4. Validasi status Open/L1/Waiting.
5. Acquire persistent lock.
6. Simpan feature snapshot.
7. Transisikan workflow sesuai jalur.

## SIEM evidence

1. Ambil alert identifier dari ticket context.
2. Query evidence hanya jika effective ON.
3. Validasi result count dan identity.
4. Simpan raw evidence dalam boundary lokal.
5. Kirim evidence ke privacy pipeline.

## Action dan partial state

Action Jira dan SIEM diverifikasi setelah dijalankan. Jika Jira berhasil tetapi SIEM gagal, simpan partial outcome dan retry hanya komponen SIEM. Idempotency mencegah action yang sudah sukses diulang.
