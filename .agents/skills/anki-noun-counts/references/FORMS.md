# Noun-count forms

Use these forms for cards that show one, two, and three of a noun. Arabic text is fully vocalised, with case endings. Separate the three Arabic phrases with an Arabic comma and a space: `، `. Do not put a full stop at the end of the Arabic text.

Copy `English text` from the input line, without any square-bracket noun hint.

Fill `Notes` with the gender-polarity statement described below.

## Patterns

Masculine noun:

`{singular nominative} وَاحِدٌ، {dual nominative}، ثَلَاثَةُ {plural genitive}`

Feminine noun:

`{singular nominative} وَاحِدَةٌ، {dual nominative}، ثَلَاثُ {plural genitive}`

`وَاحِدٌ` or `وَاحِدَةٌ` agrees with the gender of the noun. The numeral for three takes the opposite gender: `ثَلَاثَةُ` with a masculine noun, `ثَلَاثُ` with a feminine noun. Judge gender from the singular noun itself. Some masculine nouns end in `ة`, such as `خَلِيفَةٌ`. Some feminine nouns have no `ة`, such as `شَمْسٌ`.

The dual phrase is the dual noun alone. Do not add `اِثْنَانِ` or `اِثْنَتَانِ`.

## Case

- Singular noun: indefinite nominative, usually with `ٌ` or `ةٌ`
- `وَاحِدٌ` / `وَاحِدَةٌ`: indefinite nominative
- Dual: indefinite nominative, ending in `َانِ`
- `ثَلَاثَةُ` / `ثَلَاثُ`: nominative
- Plural after three: indefinite genitive

If the plural is a diptote, the genitive ends in a single fatḥa and has no tanwīn, as in `مَنَاشِفَ`.

## Gender polarity

Gender polarity is the rule that the numerals 3 to 10 take the opposite gender of the counted noun. On these cards, that rule is about the phrase with three.

Polarity applies when all of these are true:

- the numeral is 3, used on its own
- the numeral comes before the counted noun
- the counted noun is present

Then judge gender from the singular, not from the plural. `كُتُبٍ` is the plural of masculine `كِتَابٌ`, so the phrase is `ثَلَاثَةُ كُتُبٍ`. `مَنَاشِفَ` is the plural of feminine `مِنْشَفَةٌ`, so the phrase is `ثَلَاثُ مَنَاشِفَ`. A sound feminine plural does not change this: `مُسْتَشْفًى` is masculine, so the phrase is `ثَلَاثَةُ مُسْتَشْفَيَاتٍ`.

`وَاحِدٌ` / `وَاحِدَةٌ` and the dual do not use polarity. Those forms agree with the noun.

Polarity does not apply in these cases:

- the number is 1 or 2, which agree with the noun
- the number is 11 or 12, whose parts both agree with the noun
- the number is 10 inside 11 to 19, where `عَشَرَ` / `عَشْرَةَ` agrees with the noun
- the number is 20, 30, and so on up to 90, or 100 or 1000, which keep one form
- 3 to 9 multiply `مِائَة` or `أَلْف`: the numeral is masculine before `مِائَة`, as in `ثَلَاثُمِائَةٍ`, and feminine before `أَلْف`, as in `ثَلَاثَةُ آلَافٍ`, whatever the gender of the things counted
- the numeral follows the counted noun, where agreement is also allowed, as in `كُتُبٌ ثَلَاثَةٌ`

These cards use `ثَلَاثَةُ` or `ثَلَاثُ` before a plural noun, so polarity normally applies. If a card uses one of the constructions above, write that polarity does not apply and give the reason.

If a noun may be masculine or feminine, choose one gender, apply polarity to that gender, and name the chosen gender in `Notes`.

## Notes statements

Write one short English statement in `Notes`.

If polarity applies:

`Gender polarity applies: {singular noun} is {masculine|feminine}, so three is the {feminine|masculine} form {ثَلَاثَةُ|ثَلَاثُ}.`

If polarity does not apply:

`Gender polarity does not apply: {short grammatical reason}.`

## Examples

Masculine, broken plural:

- English: `One book, two books, three books.`
- Arabic: `كِتَابٌ وَاحِدٌ، كِتَابَانِ، ثَلَاثَةُ كُتُبٍ`
- Notes: `Gender polarity applies: كِتَابٌ is masculine, so three is the feminine form ثَلَاثَةُ.`

Feminine, broken plural:

- English: `1 towel, 2 towels, 3 towels.`
- Arabic: `مِنْشَفَةٌ وَاحِدَةٌ، مِنْشَفَتَانِ، ثَلَاثُ مَنَاشِفَ`
- Notes: `Gender polarity applies: مِنْشَفَةٌ is feminine, so three is the masculine form ثَلَاثُ.`

Feminine, sound plural:

- English: `One car, two cars, three cars.`
- Arabic: `سَيَّارَةٌ وَاحِدَةٌ، سَيَّارَتَانِ، ثَلَاثُ سَيَّارَاتٍ`
- Notes: `Gender polarity applies: سَيَّارَةٌ is feminine, so three is the masculine form ثَلَاثُ.`

Masculine noun ending in `ة`:

- English: `One caliph, two caliphs, three caliphs.`
- Arabic: `خَلِيفَةٌ وَاحِدٌ، خَلِيفَتَانِ، ثَلَاثَةُ خُلَفَاءَ`
- Notes: `Gender polarity applies: خَلِيفَةٌ is masculine, so three is the feminine form ثَلَاثَةُ.`

## Noun hints

A hint may be singular or plural, vocalised or unvocalised, definite or indefinite. Reduce it to the intended noun, then build the three card forms from that noun.

Examples of hints for the towel card:

- `مِنْشَفَةٌ`
- `منشفة`
- `مَنَاشِف`
- `المناشف`

All four become `مِنْشَفَةٌ وَاحِدَةٌ، مِنْشَفَتَانِ، ثَلَاثُ مَنَاشِفَ`.

## Choosing the noun

If the line includes a hint, use that noun only after checking that it is a correct Arabic translation of the English noun. If the hint is the wrong word, stop and tell the user. Do not replace it with a different noun.

If the line has no hint and more than one Arabic noun is a normal translation, ask the user which noun to use. They can then add a hint in square brackets.

Use the plural that belongs to the chosen noun. If that noun has more than one accepted plural, ask the user which plural to use.
