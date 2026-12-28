---
name: anki-noun-counts
description: Creates an Anki import file of Arabic singular, dual, and plural noun phrases from English lines such as "One book, two books, three books." Use when the user asks for counted-noun cards, singular dual plural cards, or an input file of lines such as "1 towel, 2 towels, 3 towels. [مِنْشَفَةٌ]".
---

# Anki noun counts

Create one Anki import file of counted-noun cards. Each card shows one, two, and three of a noun in English and Arabic. Follow [anki-text-import](../anki-text-import/SKILL.md) for the file format, and use the forms in [references/FORMS.md](references/FORMS.md).

## Input

The starting point is a UTF-8 text file with one or more lines of English text. Each line names one noun in a one, two, three pattern. Both words and digits are allowed:

```text
One book, two books, three books.
1 towel, 2 towels, 3 towels. [مِنْشَفَةٌ]
```

A line may end with an Arabic noun in square brackets. Use that hint when the English noun has more than one Arabic translation. The hint may be singular or plural, and vocalised or unvocalised.

Skip blank lines.

## Output

Write a UTF-8 `.txt` file with one note per input line. Default path: `anki-imports/<input-stem>.txt`, for example `anki-imports/noun-counts.txt`.

Each note uses:

- `Arabic text`: fully vocalised singular, dual, and plural phrases, with case endings
- `English text`: the English line, copied exactly, without the square-bracket hint
- `Notes`: a short statement saying whether gender polarity applies to the phrase with three
- `Arabic audio`: empty

Example:

- English: `One book, two books, three books.`
- Arabic: `كِتَابٌ وَاحِدٌ، كِتَابَانِ، ثَلَاثَةُ كُتُبٍ`
- Notes: `Gender polarity applies: كِتَابٌ is masculine, so three is the feminine form ثَلَاثَةُ.`

If polarity does not apply, `Notes` must say so and give a short grammatical reason. Use the rules and statement patterns in [references/FORMS.md](references/FORMS.md).

Do not add a tag unless the user asks for one.

## Choosing and checking the Arabic noun

If the user supplies a hint, check that it is in fact a correct translation of the English noun. The user may be mistaken, or may have copied the wrong word into the file. If the hint is the wrong word, stop and tell the user. Do not silently replace it.

The hint may arrive in any form. Convert it to the singular, dual, and plural forms required by [references/FORMS.md](references/FORMS.md).

If there is no hint and more than one Arabic noun is a normal translation, ask the user which noun to use.

## Workflow

1. Read the input file. Parse it with:

```bash
python3 .agents/skills/anki-noun-counts/scripts/parse_input.py path/to/input.txt
```

2. For each parsed line, choose the Arabic noun, check any hint, write the Arabic card text, and write the `Notes` polarity statement from [references/FORMS.md](references/FORMS.md).
3. Write a temporary TSV with three columns: `Arabic text`, `English text`, and `Notes`.
4. Write the import file:

```bash
python3 .agents/skills/anki-noun-counts/scripts/write_import.py path/to/pairs.tsv -o anki-imports/noun-counts.txt
```

5. Check the output file:
   - one record per non-blank input line
   - Arabic text matches [references/FORMS.md](references/FORMS.md)
   - English text matches the input line, without any hint
   - every supplied hint was checked against the English noun
   - `Notes` says whether gender polarity applies, with a reason when it does not
   - `Arabic audio` is empty
   - `Arabic text` values are unique
6. Tell the user the output path and that the file is ready to import into Anki.

If a script cannot run, parse the input and write the same Anki file by hand from [references/FORMS.md](references/FORMS.md) and the [anki-text-import](../anki-text-import/SKILL.md) format.

## Additional resources

- Canonical Arabic counted-noun forms: [references/FORMS.md](references/FORMS.md)
- Anki import format: [anki-text-import](../anki-text-import/SKILL.md)
