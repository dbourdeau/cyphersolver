# Notes on figaro1883jul20 (Le Figaro, 1883-07-20, Catalogue #5799)

Status: no write-up (read in part from existing decipherment; 13 of 15 cipher words = 86.7%, the printed numbers 30 and 5 open; checked against Müller's crop).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

A two-line French *GIVE* personal notice in *Le Figaro* (20 July 1883) organized into 5-character groups (59 alphabetic tokens plus 3 digits `30` and `5`), encrypted with a periodic alternating Caesar shift on the 25-letter French alphabet (omitting `w`): odd 5-character blocks shift forward by `+1` (decrypt `-1`) and even blocks shift forward by `+2` (decrypt `-2`, confirmed directly by `xtvqx -> urtou` where `x` shifts back 2 positions past omitted `w` to `u`).

## Remaining gaps
- `30` and `5` (digits printed inside the cipher groups) - blocker: open-codes; numerals embedded in the cipher text remain unread.

## Transcription doubts
- `pfg30` (Block 4, Line 1) - read: `nde` + open `[30]`; checked: image, decode; digits `30` sit between *plein de* and *[m]es pensées* as a personal code/null insertion, kept open rather than guessed.
- `uggu5` (Block 6, Line 1) - read: `sees` + open `[5]`; checked: image, decode; digit `5` sits where *t'* (*t'accompagnent*) is expected, kept open rather than expanded.
- `cuugv. fo.` (Blocks 12–13, Line 2) - read: `asset` + `en` (*embrasse ten[drement]*); checked: image, decode; truncated at line end.

## Escalation
- [x] siblings: Standalone 1883 *GIVE* periodic-shift notice; no sibling key needed.
- [x] clear-pages: All 59 alphabetic characters and digits `30`, `5` are crisp in the Didier Müller Gallica crop linked in sources.tsv.
- [x] known-keys: Solved independently by identifying the 25-letter alternating 5-char block shift (`-1 / -2`, omitting `w`); aligns with the prior proposed reading listed for Daniel Navarro Leiva (`Vendredi 20.7.1883 - 18830720-GIVE.md`).
- [x] print: Verified against Didier Müller's Gallica crop (`18830720-GIVE.jpg`).
- [x] key-rebuild: Reconstructed the exact 25-letter alternating `-1/-2` periodic cipher table from scratch.
- [n/a] retry: Not needed; block-by-block Caesar testing immediately revealed the alternating `-1 / -2` pattern.
- [n/a] physical: No physical archival visit needed; the Gallica crop resolves every character.
