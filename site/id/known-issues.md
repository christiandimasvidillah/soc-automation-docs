# Tambahan — Isu yang diselesaikan pada v1.27.9

Launcher sebelum v1.27.9 meng-hardcode `~/SOC-Automation`. Instalasi custom root dapat berhasil dibuat, tetapi launcher mencari `.venv` pada root default. Masalah ini telah diselesaikan menggunakan root-aware launcher dan metadata `.installation-root`.
