# lbs526rune1781: the scribe's name in runes, Lbs 526 I-VI 8vo, 1781

Status: read. **From the image alone 0 of 3 cipher words; with doubtful signs settled by context (26 Dec 2026 rule), 3 of 3.** One sign, the s of "Guðmunds", takes its value from the rune row of another manuscript; without it, 2 of 3.

Reykjavík, Landsbókasafn Íslands, Lbs 526 I-VI 8vo, f. 137v (handrit.is image 283). After the colophon "Skrifaðar á Skildinganesi anno MDCCLXXXI" stand fourteen runes in three groups. Seen on handrit.is only.

[Transcription](transcription.tsv) · [key](keys/key.tsv) · [decryption](texts/decryption.txt) · [reading](texts/lbs526_137v_reading.md) · [translation](texts/lbs526_137v_translation.md) · [doubtful signs](doubts.tsv) · [words](words.tsv) · [checks](verification/README.md)

This folder is one of four split from pull request #4594, one folder per key. The others: `js61verse1849` (number alphabet), `ib25sign1850` (Greek letters and runes), `lbs2121steingrimsson1745` (a rune row and the Yraletr table).

## Reading

- **Record:** "Skrifaðar á Skildinganesi anno MDCCLXXXI [hér aftan við er villuletur, líkl. nafn skrifara]" (here after it is cipher, probably the scribe's name). The record names the scribe Jón Guðmundsson.
- **Signs:** `ᛁ ᚮ ᚿ / ᚵ ᚢ ᛑ ᛘ ᚢ ᚿ ᛑ RING_FOOT / ᛋ ᚮ ᚿ` (RING_FOOT = a staff with a loop at its foot).
- **Key** (`keys/key.tsv`): the standard later Icelandic rune row (`keys/runes_standard.md`) for thirteen signs. The loop-foot staff is not in the standard row; it is *s* in the rune row of Lbs 2121 4to (1741-45, `lbs2121steingrimsson1745`), where three different words fix it (þessa, sjálfur, skrifað). That key is independent of this note.
- **Reading:** Jón Guðmunds son. **Translation:** "Jón Guðmundsson".
- The blind copyist was given only the crops and a standard rune table. It copied the same shapes, called the loop-foot staff "not in the table", and reached "Jón Guðmund[?]son" on its own.

## Counting

`python3 scripts/recount.py` reads every figure from the files (`transcription.tsv`, `doubts.tsv`, `words.tsv`, the reading and the key in `scripts/decode.py`), checks them against each other and against `profile.json` (`--check` exits 1 if they disagree), and `-v` lists each word.

- **The unit is the cipher word:** the three groups the scribe wrote, Jón / Guðmunds / son.
- **A word is a hole** when the reading brackets a letter of it. There are none.
- **From the image alone:** read words none of whose signs is doubtful in `doubts.tsv`. Every word has one.
- **With context:** doubtful signs settled by the 26 Dec 2026 rule: the image allows only a few shapes, listed before decoding (in the transcription and the blind copy); the key is independent of the passage; and only one shape gives the name.
- **The value from another manuscript.** In #4594 the loop-foot staff was a hole, because its value was fixed inside one passage only. The maintainer's review accepts a value that several different words of a text fix as a normal key value. Lbs 2121's ring-foot s is now such a value there, and it is used here as a key from outside this note. This is the only sign in the folder that rests on it, and the script gives the count without it too.

The README points both ways: "Doubtful signs are checked, not carried" (20 Nov 2026: image, decoded text in context, independent transcription) supports the context figure; "Only sure words count as read" (19 Nov 2026) and the sign-check entry point to the image figure. Both are given.

| | Words | Read | % |
|---|---:|---:|---:|
| From the image alone | 3 | 0 | 0 |
| With context | 3 | 3 | 100 |
| With context, without the Lbs 2121 value | 3 | 2 | 66.7 |

## Doubtful signs
Each place, with its alternatives and where they were seen, is in `doubts.tsv`. In short:
- ᚮ or ᛂ (2 places), ᚿ or ᛚ (3 places), ᛑ or ᛐ (2 places), ᛁ or ᛏ;
- 2.1: ᚵ, ᚴ, ᚠ or ᚦ (the blind copy settled on the k-shape with a crossing stroke after a sixfold zoom);
- 2.8: the loop-foot staff, which the blind copy also allows as a one-loop ᛒ.

In each case only one shape gives the name.

## Transcription doubts

All places are in `doubts.tsv`; the "transcription" below is the blind copy.
- ᚮ or ᛂ (2 places) - read: ᚮ; checked: image, decode, transcription; ᛂ gives *jen*.
- ᚿ or ᛚ (3 places) - read: ᚿ; checked: image, decode, transcription; ᛚ gives *jól*.
- ᛑ or ᛐ (2 places) - read: ᛑ; checked: image, decode, transcription; ᛐ gives *Gutmund*.
- ᛁ or ᛏ (1.1) - read: ᛁ; checked: image, decode, transcription; ᛏ gives *tón*.
- ᚵ, ᚴ, ᚠ or ᚦ (2.1) - read: ᚵ; checked: image, decode, transcription; only ᚵ gives the name.
- the loop-foot staff or ᛒ (2.8) - read: s; checked: image, decode, transcription; the value comes from Lbs 2121 4to, and ᛒ gives *Guðmundb*.

## Remaining gaps
- None in the reading. If the Lbs 2121 value is not accepted for the loop-foot staff, sign 2.8 is a hole (blocker: no-key-material; no rune row printed or in this manuscript lists the shape).

## Escalation
- [x] siblings: the colophon page was read; no other cipher in the manuscript is named in the record.
- [x] clear-pages: the record names the scribe, Jón Guðmundsson; no clear copy of the note exists.
- [x] known-keys: the standard rune row and the variant rows of Lbs 2121 4to and Lbs 2306 8vo f. 1v.
- [x] print: Hash 2017 (*Dark Letters, Illuminated*, University of Iceland MA thesis) lists the tables but not this note; no printed reading was found.
- [x] key-rebuild: n/a, every sign has a value.
- [x] retry: every doubtful sign retried with the key.

## Prior work
Checked on 27-28 Dec 2026:
- This repository: `gh search code` for villuletur, handrit, Lbs 526 and Guðmundsson finds nothing on this note before #4594.
- The handrit.is record calls the runes "probably the scribe's name" and names the scribe, without a reading.

## Limits
- All images are handrit.is display images seen in a browser; no full-resolution scan was seen.
- No person has checked the transcription or the reading. The blind copy and the recount are by AI agents (`verification/README.md`).

## Files and tools
- `transcription.tsv`: the frozen copy. Its data rows are byte for byte the Lbs 526 rows of the joint transcription frozen before decoding for #4594 (SHA-256 a407f44f…); only the comment lines at the top were written when the folders were split.
- `doubts.tsv`, `words.tsv`, `scripts/decode.py`, `scripts/recount.py`, `replay.py` (the adapter for `docs/_replay.py`), `verification/` (the blind copy and the checks).
- Python 3, no other software. The work was done by Andrew Beling with AI agents.
