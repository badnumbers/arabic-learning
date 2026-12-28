#!/usr/bin/env python3
"""Parse an English noun-count input file into English text and an optional Arabic hint."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HINT_LINE = re.compile(r"^(?P<english>.*?)\s*\[(?P<hint>[^\]]*)\]\s*$")


def parse_line(line: str, line_number: int) -> dict[str, str | int | None]:
    stripped = line.strip()
    if not stripped:
        raise ValueError(f"Line {line_number} is empty.")

    match = HINT_LINE.match(stripped)
    if match:
        english = match.group("english").strip()
        hint = match.group("hint").strip()
        if not english:
            raise ValueError(f"Line {line_number} has a noun hint but no English text.")
        if not hint:
            raise ValueError(f"Line {line_number} has empty square brackets.")
        if "[" in english or "]" in english:
            raise ValueError(f"Line {line_number} has unexpected square brackets in the English text.")
        return {"line": line_number, "english": english, "hint": hint}

    if "[" in stripped or "]" in stripped:
        raise ValueError(
            f"Line {line_number} has square brackets that are not a final noun hint. "
            'Use a form such as "1 towel, 2 towels, 3 towels. [مِنْشَفَةٌ]".'
        )

    return {"line": line_number, "english": stripped, "hint": None}


def parse_file(path: Path) -> list[dict[str, str | int | None]]:
    records: list[dict[str, str | int | None]] = []
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw_line.strip():
            continue
        records.append(parse_line(raw_line, line_number))
    if not records:
        raise ValueError(f"{path} contains no noun-count lines.")
    return records


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Parse English noun-count lines and optional Arabic noun hints."
    )
    parser.add_argument("input_file", help="UTF-8 text file with one English line per noun")
    args = parser.parse_args(argv)

    path = Path(args.input_file)
    try:
        records = parse_file(path)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1

    json.dump(records, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
