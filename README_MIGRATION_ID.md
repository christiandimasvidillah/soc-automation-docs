# Migrasi satu kali

1. Salin isi paket ini ke root repository `soc-automation-docs`.
2. Pertahankan folder `site/` lama untuk migrasi pertama.
3. Jalankan:

```bash
python3 -m venv .docs-venv
.docs-venv/bin/pip install -r requirements-docs.txt
.docs-venv/bin/python tools/migrate_html_to_markdown.py
```

4. Gabungkan `release-content/id` dan `release-content/en` ke Markdown yang sesuai.
5. Jalankan validasi dan build:

```bash
.docs-venv/bin/python tools/validate_site.py
.docs-venv/bin/python tools/build_site.py
```

6. Setelah berhasil, edit hanya `docs/id/*.md`, `docs/en/*.md`, dan `site-config.json`. HTML dibuat otomatis oleh GitHub Actions.
