# ib25sign1850: a scribe's signature in Greek letters and runes, ÍB 25 8vo, [1850?]

Status: read. **From the image alone 0 of 6 cipher words; with doubtful signs settled by context (26 Dec 2026 rule), 6 of 6.** Every word has one sign that another shape could be; in each case only one shape gives a word.

Reykjavík, Landsbókasafn Íslands, ÍB 25 8vo, dated "[1850?]" by the record. The same short note stands after "ritaði" (wrote) on f. 2v and on f. 4v (handrit.is images 3 and 7). Seen on handrit.is only.

[Transcription](transcription.tsv) · [keys](keys/) · [decryption](texts/decryption.txt) · readings: [2v](texts/ib25_2v_4v_reading.md), [4v](texts/ib25_4v_reading.md) · [translation](texts/ib25_2v_4v_translation.md) · [doubtful signs](doubts.tsv) · [words](words.tsv) · [checks](verification/README.md)

This folder is one of four split from pull request #4594, one folder per key. The others: `js61verse1849` (number alphabet), `lbs526rune1781` (runes), `lbs2121steingrimsson1745` (a rune row and the Yraletr table).

## Reading

- **Record:** "Aftan við eru upplýsingar um skrifarann með villuletri" (at the end is information about the scribe in cipher). The record guesses the scribe as "[Jón Jónsson Borgfirðingur?]".
- **Signs:** two witnesses that agree sign for sign: `ritaði Ιων | ᛁᚮᚿᛋ | σων` (on 4v the vowel of the last word is `ο`).
- **Keys:** words 1 and 3 in ordinary Greek letter values (`keys/greek_values.tsv`), as Icelandic scribes used them for Icelandic words (compare Lbs 319 8vo); word 2 in the standard later Icelandic rune row (`keys/runes_standard.md`).
- **Reading:** «ritaði» Jón, Jóns son. **Translation:** "Written by Jón, Jón's son" (Jón Jónsson).
- The blind copyist read the runes "Jóns" on its own. Not told of Greek letters, it took words 1 and 3 for Latin cursive ("/wr", "s̃ar").
- The reading fits the record's guess (Jón Jónsson) but does not prove that the writer is Jón Jónsson Borgfirðingur.

## Counting

`python3 scripts/recount.py` reads every figure from the files (`transcription.tsv`, `doubts.tsv`, `words.tsv`, the readings and the key in `scripts/decode.py`), checks them against each other and against `profile.json` (`--check` exits 1 if they disagree), and `-v` lists each word.

- **The unit is the cipher word.** "ritaði" is clear and is not counted. The two witnesses are counted as written: three words each, six in all.
- **A word is a hole** when the reading brackets a letter of it. There are none.
- **From the image alone:** read words none of whose signs is doubtful in `doubts.tsv`.
- **With context:** doubtful signs settled by the 26 Dec 2026 rule: the image allows only a few shapes, listed before decoding (in the transcription and the blind copy); the key is independent of the passage; and only one shape gives a word.

The README points both ways: "Doubtful signs are checked, not carried" (20 Nov 2026: image, decoded text in context, independent transcription) supports the context figure; "Only sure words count as read" (19 Nov 2026) and the sign-check entry point to the image figure. Both are given.

| | Words | Read | % |
|---|---:|---:|---:|
| From the image alone | 6 | 0 | 0 |
| With context | 6 | 6 | 100 |

## Doubtful signs
Each place, with its alternatives and where they were seen, is in `doubts.tsv`. In short:
- the last sign of words 1 and 3, ν or r (4 places): a Latin r gives no word;
- the vowel of word 3, ω, o or a (2 places): a gives "san";
- the first sign of word 1, Ι or l (2 places);
- the runes ᚮ or ᛂ, and ᚿ or ᛚ (2 places each): ᛂ and ᛚ give "jens" and "jóls".

## Transcription doubts

All places are in `doubts.tsv`; the "transcription" below is the blind copy.
- ν or r (4 places) - read: ν; checked: image, decode, transcription; a Latin r gives no word.
- ω, ο or a (2 places, word 3) - read: ω on 2v, ο on 4v; checked: image, decode, transcription; a gives *san*.
- Ι or l (2 places) - read: Ι; checked: image, decode, transcription; l gives *lón*.
- ᚮ or ᛂ, and ᚿ or ᛚ (2 places each) - read: ᚮ and ᚿ; checked: image, decode, transcription; the others give *jens* and *jóls*.

## Remaining gaps
- None in the reading. Whether the writer is Jón Jónsson Borgfirðingur, as the record guesses, is not settled by the note.

## Escalation
- [x] siblings: both witnesses (2v, 4v) were opened and copied.
- [x] clear-pages: the record's note on the scribe was read; no clear copy of the note exists.
- [x] known-keys: Greek letter values and the standard rune row; the villuletur tables of Lbs 4858 8vo, JS 149 fol. and Lbs 908 8vo give nothing here.
- [x] print: Hash 2017 (*Dark Letters, Illuminated*, University of Iceland MA thesis) lists the tables but not this note; no printed reading was found.
- [x] key-rebuild: n/a, both keys are standard and give every sign.
- [x] retry: every doubtful sign retried with both keys.

## Prior work
Checked on 27-28 Dec 2026:
- This repository: `gh search code` for villuletur, handrit, ÍB 25 and Borgfirðingur finds nothing on this note before #4594.
- The handrit.is record guesses the scribe (credited as identification) and says the note is in cipher, without a reading.

## Limits
- All images are handrit.is display images seen in a browser; no full-resolution scan was seen.
- No person has checked the transcription or the reading. The blind copy and the recount are by AI agents (`verification/README.md`).

## Files and tools
- `transcription.tsv`: the frozen copy. Its data rows are byte for byte the ÍB 25 rows of the joint transcription frozen before decoding for #4594 (SHA-256 a407f44f…); only the comment lines at the top were written when the folders were split.
- `doubts.tsv`, `words.tsv`, `scripts/decode.py`, `scripts/recount.py`, `replay.py` (the adapter for `docs/_replay.py`), `verification/` (the blind copy and the checks).
- Python 3, no other software. The work was done by Andrew Beling with AI agents.
