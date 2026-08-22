#!/usr/bin/env python3

from pathlib import Path
import json
import re
import sys


ROOT = Path(".").resolve()

IGNORED_DIRECTORIES = {
    ".git",
    ".docs-venv",
    ".venv",
    "__pycache__",
    ".build",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    "node_modules",
}

PROHIBITED_NAMES = {
    ".env",
}

PROHIBITED_SUFFIXES = {
    ".key",
    ".pem",
    ".p12",
    ".pfx",
    ".sqlite",
    ".sqlite3",
    ".db",
    ".jsonl",
}

INDONESIAN_WORDS = re.compile(
    r"\b("
    r"jika|untuk|yang|tidak|dengan|setelah|sebelum|"
    r"gunakan|periksa|pastikan|halaman|tiket|berhasil|gagal"
    r")\b",
    re.IGNORECASE,
)


def is_ignored(path: Path) -> bool:
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return True

    return any(
        part in IGNORED_DIRECTORIES
        for part in relative.parts
    )


def documentation_pages(language: str) -> set[str]:
    directory = ROOT / "docs" / language

    if not directory.is_dir():
       ()

    return {
        path.stem
        for path in directory.glob("*.md")
        if path.is_file()
    }


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    id_pages = documentation_pages("id")
    en_pages = documentation_pages("en")

    id_only = sorted(id_pages - en_pages)
    en_only = sorted(en_pages - id_pages)

    if id_only or en_only:
        errors.append(
            "ID/EN parity mismatch: "
            f"ID-only={id_only}, EN-only={en_only}"
        )

    scanned_files = 0
    ignored_files = 0

    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue

        if is_ignored(path):
            ignored_files += 1
            continue

        scanned_files += 1

        if path.name in PROHIBITED_NAMES:
            errors.append(
                f"prohibited file: {path.relative_to(ROOT)}"
            )
            continue

        if path.suffix.lower() in PROHIBITED_SUFFIXES:
            errors.append(
                f"prohibited file: {path.relative_to(ROOT)}"
            )

    english_directory = ROOT / "docs" / "en"

    if english_directory.is_dir():
        for path in sorted(english_directory.glob("*.md")):
            text = path.read_text(
                encoding="utf-8",
                errors="replace",
            )

            matches = sorted(
                {
                    match.group(0).lower()
                    for match in INDONESIAN_WORDS.finditer(text)
                }
            )

            if matches:
                warnings.append(
                    f"possible untranslated text in "
                    f"{path.relative_to(ROOT)}: {matches}"
                )

    status = "FAIL" if errors else "PASS"

    report = {
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "pages_per_language": {
            "id": len(id_pages),
            "en": len(en_pages),
        },
        "scanned_files": scanned_files,
        "ignored_local_files": ignored_files,
        "ignored_directories": sorted(IGNORED_DIRECTORIES),
        "policy": (
            "Repository source validation with controlled "
            "local-build-directory exclusions"
        ),
    }

    print(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False,
        )
    )

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())