---
name: anki-text-import
description: Writes plain-text files that Anki can import as notes for the Arabic word - Arabic audio - English word note type. Use when creating, editing, or validating Anki decks, flashcards, CSV/TSV/TXT import files, or other Anki-importable Arabic study material.
---

# Anki text import

Write UTF-8 plain-text files that Anki can import through **File → Import**. Follow Anki's text-file rules in [references/REFERENCE.md](references/REFERENCE.md). Prefer the defaults below unless the user asks for a different layout.

## Default note type

Use `Arabic word - Arabic audio - English word` unless the user names another note type.

Include these four fields, in this order:

1. `Arabic text`
2. `Arabic audio`
3. `English text`
4. `Notes`

Fill `Arabic text` and `English text`. Leave `Arabic audio` and `Notes` empty so they can be completed later in Anki. Do not invent audio filenames, and do not try to synthesize Arabic speech.

`Arabic text` is the first field, so it must be unique within this note type. Anki uses it to detect duplicates.

Add a fifth `Tags` column only when notes need tags.

## Defaults

- File extension: `.txt`
- Encoding: UTF-8 without a BOM
- Separator: tab
- One note per record
- `#notetype:Arabic word - Arabic audio - English word`
- `#html:false`, unless a field contains HTML, `<br>`, images, or `[sound:...]` references
- `#deck:` only when the target deck is known
- File headers at the top, in this order:
  1. `#separator:Tab`
  2. `#html:false` or `#html:true`
  3. `#columns:` with the four field names, separated by tabs
  4. `#notetype:Arabic word - Arabic audio - English word`
  5. `#deck:` when the target deck is known
  6. `#tags:` only when every note should share the same tags
  7. `#tags column:5` when a tags column is present

Do not use colon as the separator.

## Workflow

1. Write the headers for the default note type, then one record per line.
2. Keep four fields on every record, or five when tags are included. Empty `Arabic audio` and `Notes` fields still need their tab separators.
3. Quote a field when it contains the separator, a double quote, or a newline. Escape an internal double quote as `""`.
4. For a line break inside a field, prefer `<br>` with `#html:true`.
5. If `#html:true`, write literal `<`, `>`, and `&` as `&lt;`, `&gt;`, and `&amp;`.
6. Put custom IDs in `Arabic text` only if the user asks for IDs. Do not invent Anki GUIDs.
7. Check the finished file against the checklist below before handing it over.

If the user later supplies audio files, put `[sound:filename.mp3]` in `Arabic audio`, set `#html:true`, and tell the user to copy the audio files into Anki's `collection.media` folder before import. Media filenames must not include directories.

## Checklist

- [ ] File is plain text, UTF-8, no BOM
- [ ] Headers use `#key:value` and sit on their own lines at the top
- [ ] `#separator` appears before `#columns`
- [ ] `#notetype` is `Arabic word - Arabic audio - English word`, unless the user requested another type
- [ ] `#columns` lists `Arabic text`, `Arabic audio`, `English text`, and `Notes` in that order
- [ ] Every record has the same field count as `#columns`
- [ ] `Arabic text` and `English text` are filled
- [ ] `Arabic audio` and `Notes` are empty unless the user provided values
- [ ] `Arabic text` values are unique
- [ ] Fields that contain tabs, quotes, or newlines are quoted
- [ ] HTML, media, and `<br>` appear only with `#html:true`
- [ ] No record begins with `#`

## Example

```text
#separator:Tab
#html:false
#columns:Arabic text	Arabic audio	English text	Notes
#notetype:Arabic word - Arabic audio - English word
كِتَاب		book	
مَرْحَبًا		hello	
"قال: ""أهلاً"""		He said: "hello"	
```

The field names in `#columns` and the values in each record are separated by tab characters. The empty `Arabic audio` and `Notes` fields appear as consecutive tabs, or as a trailing tab at the end of the line.

## Additional resources

- Full import rules, header table, quoting, media, and duplicate handling: [references/REFERENCE.md](references/REFERENCE.md)
- Official Anki manual: https://docs.ankiweb.net/manual/importing/text-files
