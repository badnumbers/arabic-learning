#!/usr/bin/env python3
"""Generate an Anki import file of Arabic and English dates for one month."""

from __future__ import annotations

import argparse
import calendar
import sys
from datetime import date
from pathlib import Path

WEEKDAYS_EN = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday",
)
WEEKDAYS_AR = (
    "الِاثْنَيْن",
    "الثُّلَاثَاء",
    "الأَرْبِعَاء",
    "الخَمِيس",
    "الجُمُعَة",
    "السَّبْت",
    "الأَحَد",
)
MONTHS_EN = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)
MONTHS_AR = (
    "كَانُون الثَّانِي",
    "شُبَاط",
    "آذَار",
    "نِيسَان",
    "أَيَّار",
    "حَزِيرَان",
    "تَمُّوز",
    "آب",
    "أَيْلُول",
    "تِشْرِين الأَوَّل",
    "تِشْرِين الثَّانِي",
    "كَانُون الأَوَّل",
)
EASTERN_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
NOTE_TYPE = "Arabic word - Arabic audio - English word"
NOTE_TAG = "Dates"


def parse_month_year(text: str) -> tuple[int, int]:
    parts = text.strip().split()
    if len(parts) != 2:
        raise ValueError('Expected a month and year in English, for example "December 2026".')

    month_name, year_text = parts
    try:
        month = MONTHS_EN.index(month_name) + 1
    except ValueError as exc:
        raise ValueError(
            f'Unknown month "{month_name}". Use a full English month name, for example "December 2026".'
        ) from exc

    if not year_text.isdigit() or len(year_text) != 4:
        raise ValueError(f'Unknown year "{year_text}". Use a four-digit year, for example "December 2026".')

    return int(year_text), month


def english_ordinal(day: int) -> str:
    if 10 <= day % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(day % 10, "th")
    return f"{day}{suffix}"


def format_arabic(day: date) -> str:
    weekday = WEEKDAYS_AR[day.weekday()]
    eastern_day = str(day.day).translate(EASTERN_DIGITS)
    month = MONTHS_AR[day.month - 1]
    return f"{weekday} {eastern_day} {month}"


def format_english(day: date) -> str:
    weekday = WEEKDAYS_EN[day.weekday()]
    month = MONTHS_EN[day.month - 1]
    return f"{weekday}, {english_ordinal(day.day)} {month} (Levantine)"


def default_output_path(year: int, month: int) -> Path:
    month_slug = MONTHS_EN[month - 1].lower()
    return Path("anki-imports") / f"{month_slug}-{year}.txt"


def render_file(year: int, month: int) -> str:
    last_day = calendar.monthrange(year, month)[1]
    lines = [
        "#separator:Tab",
        "#html:false",
        "#columns:Arabic text\tArabic audio\tEnglish text\tNotes",
        f"#notetype:{NOTE_TYPE}",
        f"#tags:{NOTE_TAG}",
    ]
    for day_number in range(1, last_day + 1):
        current = date(year, month, day_number)
        lines.append(f"{format_arabic(current)}\t\t{format_english(current)}\t")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description='Generate an Anki import file of dates for one month, for example "December 2026".'
    )
    parser.add_argument("month_year", help='Month and year in English, for example "December 2026"')
    parser.add_argument(
        "-o",
        "--output",
        help="Output path. Defaults to anki-imports/<month>-<year>.txt",
    )
    args = parser.parse_args(argv)

    try:
        year, month = parse_month_year(args.month_year)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 1

    output_path = Path(args.output) if args.output else default_output_path(year, month)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_file(year, month), encoding="utf-8")
    print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
