#!/usr/bin/env python3
"""Write an Anki import file from Arabic, English, and Notes noun-count rows."""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

NOTE_TYPE = "Arabic word - Arabic audio - English word"


def quote_field(value: str) -> str:
    if any(character in value for character in "\t\"\n"):
        return '"' + value.replace('"', '""') + '"'
    return value


def read_rows(path: Path) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    seen_arabic: set[str] = set()
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        for row_number, row in enumerate(reader, start=1):
            if not row or all(not field.strip() for field in row):
                continue
            if len(row) != 3:
                raise ValueError(
                    f"{path}:{row_number} must have three tab-separated fields: "
                    "Arabic text, English text, and Notes."
                )
            arabic, english, notes = (field.strip() for field in row)
            if not arabic or not english or not notes:
                raise ValueError(
                    f"{path}:{row_number} is missing Arabic text, English text, or Notes."
                )
            if arabic in seen_arabic:
                raise ValueError(f"{path}:{row_number} repeats Arabic text: {arabic}")
            seen_arabic.add(arabic)
            rows.append((arabic, english, notes))
    if not rows:
        raise ValueError(f"{path} contains no noun-count rows.")
    return rows


def default_output_path(pairs_path: Path) -> Path:
    return Path("anki-imports") / f"{pairs_path.stem}.txt"


def render_file(rows: list[tuple[str, str, str]]) -> str:
    lines = [
        "#separator:Tab",
        "#html:false",
        "#columns:Arabic text\tArabic audio\tEnglish text\tNotes",
        f"#notetype:{NOTE_TYPE}",
    ]
    for arabic, english, notes in rows:
        lines.append(
            "\t".join(
                (
                    quote_field(arabic),
                    "",
                    quote_field(english),
                    quote_field(notes),
                )
            )
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Write an Anki import file from tab-separated Arabic text, English text, and Notes."
        )
    )
    parser.add_argument(
        "pairs_file",
        help="UTF-8 TSV with Arabic text, English text, and Notes",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Output path. Defaults to anki-imports/<pairs-file-stem>.txt",
    )
    args = parser.parse_args(argv)

    pairs_path = Path(args.pairs_file)
    try:
        rows = read_rows(pairs_path)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    output_path = Path(args.output) if args.output else default_output_path(pairs_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_file(rows), encoding="utf-8")
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
