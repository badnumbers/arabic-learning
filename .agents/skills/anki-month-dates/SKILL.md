---
name: anki-month-dates
description: Creates an Anki import file of fully vocalised Arabic dates and matching English dates for every day of a given month and year. Use when the user asks for date cards, calendar dates, days of the month, or an Anki deck such as December 2026.
---

# Anki month dates

Create one Anki import file containing the Arabic and English date for each day of a requested month. Follow [anki-text-import](../anki-text-import/SKILL.md) for the file format, and use the forms in [references/FORMS.md](references/FORMS.md).

## Input

The input is a month and year in English, for example `December 2026`.

## Output

Write a UTF-8 `.txt` file with one note per day of that month. Default path: `anki-imports/<month>-<year>.txt`, for example `anki-imports/december-2026.txt`.

Each note uses:

- `Arabic text`: fully vocalised Arabic date, without case endings
- `English text`: British date, with weekday, ordinal day, and month, followed by `(Levantine)`
- `Arabic audio` and `Notes`: empty
- tag: `Dates`

Tag every note `Dates`. Because every note shares that tag, use the file header `#tags:Dates`.

Omit the year from both languages.

Example for 4 November 2026:

- Arabic: `الأَرْبِعَاء ٤ تِشْرِين الثَّانِي`
- English: `Wednesday, 4th November (Levantine)`

Use Levantine month names such as `تِشْرِين الثَّانِي`, Eastern Arabic numerals, and the exact weekday and month spellings in [references/FORMS.md](references/FORMS.md). Compute the weekday from the Gregorian calendar for that month and year, including leap days.

## Workflow

1. Read the requested month and year.
2. Run the generator:

```bash
python3 .agents/skills/anki-month-dates/scripts/generate_month_dates.py "December 2026"
```

3. Check the output file:
   - one record per day of that month
   - leap years include 29 February
   - Arabic text matches [references/FORMS.md](references/FORMS.md)
   - English text uses ordinals such as `1st`, `2nd`, `3rd`, `4th`
   - English text ends with `(Levantine)`
   - `Arabic audio` and `Notes` are empty
   - the file includes `#tags:Dates`
4. Tell the user the output path and that the file is ready to import into Anki.

If the generator cannot run, write the same file by hand from [references/FORMS.md](references/FORMS.md) and the [anki-text-import](../anki-text-import/SKILL.md) format.

## Additional resources

- Canonical Arabic and English date forms: [references/FORMS.md](references/FORMS.md)
- Anki import format: [anki-text-import](../anki-text-import/SKILL.md)
