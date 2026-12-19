---
name: anki-text-import
description: Writes plain-text files that Anki can import as notes. Use when creating, editing, or validating Anki decks, flashcards, CSV/TSV/TXT import files, cloze notes, or other Anki-importable study material.
---

# Anki text import

Write UTF-8 plain-text files that Anki can import through **File → Import**. Follow Anki's text-file rules in [references/REFERENCE.md](references/REFERENCE.md). Prefer the defaults below unless the user asks for a different layout.

## Defaults

- File extension: `.txt`
- Encoding: UTF-8 without a BOM
- Separator: tab
- One note per record
- First field unique within the note type
- File headers at the top, in this order:
  1. `#separator:Tab`
  2. `#html:true` or `#html:false`
  3. `#columns:` with one name per column, separated by tabs
  4. `#notetype:` when the target note type is known
  5. `#deck:` when the target deck is known
  6. `#tags:` only when every note should share the same tags
  7. `#tags column:` when tags vary by note

Use `#html:true` when any field contains HTML, `<br>`, images, or `[sound:...]` references. Otherwise use `#html:false`.

Do not use colon as the separator. Cloze markup uses colons.

## Workflow

1. Choose the note type and fields. Match `#columns` to those fields. Add a tags column when notes need different tags.
2. Write the headers, then one record per line.
3. Keep the same number of fields on every record. The first non-comment line sets the field count. Extra fields are dropped; missing fields become blank.
4. Quote a field when it contains the separator, a double quote, or a newline. Escape an internal double quote as `""`.
5. For a line break inside a field, prefer `<br>` with `#html:true`. Quoted multiline fields fail for cloze deletions that span lines.
6. If `#html:true`, write literal `<`, `>`, and `&` as `&lt;`, `&gt;`, and `&amp;`.
7. Put custom IDs in the first field. Do not invent Anki GUIDs.
8. Check the finished file against the checklist below before handing it over.

## Field content

- Tags are space-separated, for example `vocab nouns`.
- Images: `<img src="filename.jpg">`
- Audio: `[sound:filename.mp3]`
- Media filenames must not include directories. Tell the user to copy media files into Anki's `collection.media` folder before import.
- Cloze notes use the `Cloze` note type and markup such as `{{c1::answer}}` or `{{c1::answer::hint}}`.

## Checklist

- [ ] File is plain text, UTF-8, no BOM
- [ ] Headers use `#key:value` and sit on their own lines at the top
- [ ] `#separator` appears before `#columns`
- [ ] Every record has the same field count as `#columns`
- [ ] Fields that contain tabs, quotes, or newlines are quoted
- [ ] First fields are unique
- [ ] HTML, media, and `<br>` appear only with `#html:true`
- [ ] No record begins with `#`

## Example

A Basic Arabic vocabulary file:

```text
#separator:Tab
#html:true
#columns:Front	Back	Tags
#notetype:Basic
#deck:Arabic
#tags column:3
كِتَاب	book	vocab nouns
مَرْحَبًا	hello	vocab greetings
"قال: ""أهلاً"""	He said: "hello"	vocab phrases
```

The `Front`, `Back`, and `Tags` values in `#columns` and in each record are separated by tab characters.

## Additional resources

- Full import rules, header table, quoting, media, and duplicate handling: [references/REFERENCE.md](references/REFERENCE.md)
- Official Anki manual: https://docs.ankiweb.net/manual/importing/text-files
