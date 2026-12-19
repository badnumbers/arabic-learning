# Anki text-file import reference

Source: [Text Files - Anki Docs](https://docs.ankiweb.net/manual/importing/text-files). Cloze markup: [Adding/Editing - Anki Docs](https://docs.ankiweb.net/editing.html#cloze-deletion).

## File requirements

Anki can import a plain-text file whose fields are separated by commas, semicolons, or tabs, if:

- The file is plain text, such as `myfile.txt`. Spreadsheet, RTF, and Word files must be saved as plain text first.
- The file is UTF-8. Arabic and other non-Latin text require UTF-8.
- Write UTF-8 without a BOM. A BOM can prevent Anki from reading `#` headers.
- Anki takes the field count from the first non-comment line. Later records with fewer fields get blank fields. Extra fields are not imported.
- Anki guesses the separator unless a `#separator` header sets it.

Fields can map to any note field, including tags. The importer also chooses the destination deck, unless a card template overrides the deck.

## Separators, quotes, and newlines

A simple three-field file:

```text
apple;banana;grape
first field;second field;third field
```

Quote a field to include the separator or a newline:

```text
hello;"this is
a two line answer"
two;this is a one line field
"this includes a ; (semicolon)";another field
```

Escape a double quote inside a quoted field by doubling it:

```text
field one;"field two with ""escaped quotes"" inside it"
```

HTML line breaks also work, and require **Allow HTML in fields** or `#html:true`:

```text
hello; this is<br>a two line answer
two; this is a one line one
```

Quoted multiline fields do not work correctly for cloze deletions that span multiple lines. Use HTML newlines in that case.

A tags field can sit beside the note fields:

```text
first field;second field;tags
```

A line whose first character is `#` is ignored, unless it is a recognized `#key:value` header:

```text
# this is a comment and is ignored
foo bar;bar baz;baz quux
field1;field2;field3
```

## HTML

With HTML enabled, Anki treats imported field text as HTML. Turn HTML off when field text contains angle brackets or other HTML syntax that should stay literal.

If HTML is on and the field still needs a literal angle bracket or ampersand:

| Character | Replacement |
| --- | --- |
| `<` | `&lt;` |
| `>` | `&gt;` |
| `&` | `&amp;` |

## Media

Copy audio and image files into the collection's `collection.media` folder. Do not put subdirectories in that folder.

Then put the media reference in a field:

```text
<img src="myimage.jpg">
```

```text
[sound:myaudio.mp3]
```

Enable **Allow HTML** or `#html:true` when importing these references. Do not rely on a template such as `<img src="{{field name}}">`; Anki does not support that pattern.

## Duplicates and updating

Anki uses the first field to decide whether a note is unique. By default, if an imported first field matches an existing note of the same type, Anki updates the existing note's other fields.

The import dialog can instead ignore duplicates or import them as new notes. Match scope can be **note type**, or **note type and deck**.

Updated notes stay in their current decks and keep their scheduling. They are not moved to the deck chosen in the import dialog.

## File headers

Anki 2.1.54+ reads `#key:value` headers from separate lines at the top of the file.

| Key | Allowed values | Behaviour |
| --- | --- | --- |
| `separator` | `Comma`, `Semicolon`, `Tab`, `Space`, `Pipe`, `Colon`, or the literal character | Sets the field separator. |
| `html` | `true`, `false` | Sets whether fields are treated as HTML. |
| `tags` | Space-separated tags | Adds those tags to every imported note. |
| `columns` | Column names, split with the separator | Sets the column count and shows those names during import. |
| `notetype` | Note type name or id | Presets the note type if it exists. |
| `deck` | Deck name or id | Presets the deck if it exists. |
| `notetype column` | `1`, `2`, `3`, … | Column that holds each note's type name or id. |
| `deck column` | `1`, `2`, `3`, … | Column that holds each note's deck name or id. |
| `tags column` | `1`, `2`, `3`, … | Column that holds each note's tags. |
| `guid column` | `1`, `2`, `3`, … | Column that holds each note's GUID. |

Put `#separator` before `#columns`, because column names are split with that separator.

### Notetype column

A notetype column lets one file contain more than one note type. Regular columns then map in order: the first regular column fills the first field of each note type, the second regular column fills the second field, and so on. Deck, tags, notetype, and GUID columns are not regular columns.

### Deck column

A deck column places each new note's cards in the named deck. If that deck does not exist, Anki creates it.

### GUID column

Anki assigns each note a GUID. If notes were exported with GUIDs, keep those GUIDs unchanged so a later import can update the same notes.

Do not invent GUIDs such as `MYNOTE0001`. Put custom IDs in the first field instead. Anki can match duplicates on the first field or on a GUID.

If a row has a non-empty GUID that already exists, Anki will not create a duplicate.

## Cloze notes

Cloze notes use Anki's `Cloze` note type. Hide text with:

```text
Canberra was founded in {{c1::1913}}.
```

Use another number for another card from the same note:

```text
{{c2::Canberra}} was founded in {{c1::1913}}.
```

A hint uses a second `::`:

```text
{{c1::Canberra::city}} was founded in 1913
```

The default Cloze note type also has an Extra field, shown on the answer side.
