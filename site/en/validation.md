# Addition — Custom-root acceptance test

A release passes only when all of the following checks pass:

- Default installation root.
- Custom installation root.
- Root discovery from launcher location.
- Root discovery from `.installation-root`.
- `SOC_AUTOMATION_ROOT` override.
- Explicit `--root` override.
- Launcher locates `.venv/bin/python`.
- Launcher locates `current/VERSION`.
- Failure messages show the effective root and expected path.
- Python compilation, manifest, checksum, and ZIP integrity.
