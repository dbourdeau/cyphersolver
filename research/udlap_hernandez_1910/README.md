# Fidencio Hernández and Porfirio Díaz, 1910: a partial key, checked on two telegrams

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*.
No image is copied here. All readings of the images are by Claude models; no person has checked them.

| Folio | Telegram | Use here |
|---|---|---|
| 4038 | Ixtlán to Mexico City, 20 December 1910, Lic. Fidencio Hernández and Guillermo Meixueiro to President Díaz, first sheet; 51 numbers, with a letter of the time under them | gives the key |
| 5145 | Díaz to Lic. Fidencio Hernández, Ixtlán de Juárez, 26 November 1910, 11.35 am; 34 numbers, no letters | test |
| 5150 | the same, 26 November 1910, 6 pm; 36 numbers, no letters | test |

**The messages were already known.** The UDLAP record of each folio prints the text. This folder adds no reading. It adds a key, and a check of it.

## Facts

**Key.** `key.tsv` has 24 numbers, taken only from the letters under the numbers of folio 4038: 15 numbers seen twice or more, 9 seen once (weak).
Three letters under the numbers could not be decided and give no value (4:4, 5:1, 6:5).

**Test.** The key was frozen and hashed before the printed texts of 5145 and 5150 were opened. The criterion was hashed before any image was opened:
agreement at least 0.85, at least 0.30 above the best of 200 tables with shuffled letters, on at least 12 places whose number is in the key.

| | Places in the test | Agree | Best of 200 shuffled | Distinct numbers | Only numbers seen twice in 4038 | Criterion |
|---|---|---|---|---|---|---|
| 5145 | 13 of 34 | **13** | 0.6154 | 8 of 8 | 11 of 11 | reached |
| 5150 | 16 of 36 | **16** | 0.4375 | 12 of 12 | 7 of 7 | reached |

- In 5145 eight places (*ayudante*) were known to us before the protocol and are left out. Six of them have a value in the key; all six agree.
- 5145 is one place above the minimum of 12. As fixed in advance, two new readers copied its 13 places again without seeing the first copies: the same 13 numbers, so the count stays 13 of 13.
- The other places have no value in the key and are not counted.

**What the key gives by itself.** Of the 15 cipher words of the two telegrams it writes out 2 in full (*son* and *de*, in 5150). The other words are known from the printed text, not from the key. This is a partial key.

**One disagreement in the source of the key.** Against the printed text of 4038 the table agrees at 49 of 50 places. At 5:8, in *interésale*, the number is 89 = t where the text has l. The letter under it is blotted. 89 = t is seen at two other places of the sheet and once in 5145. Probably a slip of the clerk.

## Exploratory, after the test

- **19 more values**, read off the known texts by position (they are in `pairs.tsv`, column `clear`, not in `key.tsv`). 10 are seen twice or more, always with the same letter. They have not been tested.
- **The grid.** All 43 numbers fit a table of three blocks of tens by ten units, with up to three numbers for one letter:

| Tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 2, 3 | l | c | | m | x | f | r | h | | |
| 4, 5, 6 | g | | i | e | u | d | | | | a |
| 7, 8, 9 | o | s | v | n | q | | | | y | t |

  The 24 frozen values fill 13 cells without a clash. They foresee 11 of the 19 other values, all 11 correctly. The other 8 are in cells the frozen key does not reach.
- This kind of table is not new: it is described for other correspondents of Díaz in the same collection, for example in [trevino1910](../../targets/trevino1910/NOTES.md) and [mier1910](../../targets/mier1910/NOTES.md) (Andrew Beling, PR #5221). The letters stand in other cells here.
- **Other tables.** The key was compared with the number keys of the Mexican folders of 1910 and 1911 in `targets/`. None is the same: the most equal letters are 3, in 14 common numbers, with [hernandez1910](../../targets/hernandez1910/NOTES.md).

## Hypothesis

Díaz and Hernández probably had a table of their own. That rests on three sheets of November and December 1910.

## Prior work

Looked up on 31 December 2026 (main at a0e38f9b505), in `targets/`, `research/`, `catalogue.json` and `research/leads.json`: no entry for these folios or this correspondence.
[hernandez1910](../../targets/hernandez1910/NOTES.md) (PR #4658) is General Juan A. Hernández and Ramón Corral; [hernandez1911](../../targets/hernandez1911/NOTES.md) is Braulio Hernández. Both are other people with other ciphers.
Not searched: open issues and pull requests, printed works, newspapers, DECODE.

## How it was made

Two AI agents copied each sheet from crops without heading, folio or names, and without the key or the text. Their copies give the same number at all 121 places. A third agent decided the doubtful places.
On 4038 the letters under the numbers are visible, so those copies are not blind to the text. Folio 4039, the second sheet of 4038, was not available. Folio 4965 (24 November, first sheet in clear) was not used.
The text of 4038 was opened only after the key was frozen.

SHA-256 of the texts written at the time (in French, not included): protocol `ce0b2bca3a57dbe4f07f09f3d704d7a4028eadcbad27b68c17d197350666e895`,
second note, before the printed texts were opened `d7342fcf83694a9b8f91ce0685b2f1a1d2eb0c4158ef54133a15e698e0baf5fd`,
key `3765a868dcec416991adb826ac83a134e7975a1736e12bbe091bea12b6108a8c` (`key.tsv`, unchanged).

## Files

- `key.tsv` - the frozen key.
- `pairs.tsv` - every copied number and clear word: both copies, the letter under the number, the letter of the key, the letter of the printed text, the second copy of 5145.
- `replay.py` - `python3 -I -B replay.py` recounts the figures of the key, the test and the grid. The comparison with other tables is not in it.

Credit: the clerk of 1910 for the letters; UDLAP for the scans and the texts.
