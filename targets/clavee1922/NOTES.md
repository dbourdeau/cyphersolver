# The Clave E letters of September to December 1922 (CEHM-Carso DCXXI.6-7)

Status: no write-up

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Why no write-up: George Lasry read these 19 letters first, on The WWI Cipher Repository in December 2026 (his file of
30 Dec 2026, `research/ww1ciphers_lasry_2026-12-30b/decryptions.md` and `records.json`). We read them again here, with
our key and from our own transcription, as a check. Others read them first, so by the Perwich 1670 precedent there is
no page. The outcome method is "read from existing decipherment".

## Sources

- Mexico City, Centro de Estudios de Historia de México (CEHM-Carso), Fondo DCXXI (Archivo de Félix Díaz), boxes 6
  and 7: DCXXI.6.614.1, 6.620.1, 7.631.2, 7.632.1, 7.638.1, 7.647.2, 7.648.1, 7.648.2, 7.656.2, 7.661.2, 7.664.2,
  7.674.1, 7.675.1, 7.679.1, 7.687.2, 7.699.2, 7.702.2, 7.706.1, 7.717.1.
- Scans: the CEHM visor, `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/<box>/<file>/<item>/DCXXI.<box>.<file>.<item>.000N.jpg`,
  e.g. https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/674/1/DCXXI.7.674.1.0001.jpg. We fetched 31 pages
  with `scripts/fetch.sh` (curl, one request at a time, 2 s apart) into `scans/`, which is git-ignored.
- His file: the ww1ciphers records m/15918 to m/15955. We used only the local file in `research/`; no ww1ciphers.com
  page was fetched.

## Key used

The Clave E table of [targets/servin1923](../servin1923/NOTES.md) ([key.tsv](../servin1923/key.tsv), rows marked E).
It was rebuilt there from the period clear texts of the Díaz papers (credits in `../servin1923/profile.json`: the
contemporary decipherments, Brice Dudout with Claude agents, Daniel Bourdeau's pointers, Andrew Beling's letters).
`scripts/decode.py` reads our transcription and that file.

Values these letters need that `key.tsv` does not give are in [key_local.tsv](key_local.tsv), each with its evidence
from these sheets: 11 = LL as well as EL in DCXXI.6.614.1; 80 = PRESIDENTE (pencil, 7.631.2); 83 = FUERZA (pencil,
7.638.1); 48 = RR (pencil "serranos", 7.647.2); 98 = HOY (pencil, 7.648.1; used again by sense in 7.706.1); 97 = URGE
and 84 = ENVIADO (pencil, 7.706.1). They are marked * in `decryption.txt`. His groups give no value for 80, 83, 97,
84 and 98, and none for 54 (H, Hughes), 58 (L, Calles, planeta), which our key has.

## Method

1. Each letter transcribed from the scan first (overview, then 2-8x crops), before his groups for that letter were
   opened; doubtful figures marked `?`. [transcription.txt](transcription.txt): letter, run, groups, remark.
2. `scripts/decode.py` -> [decryption.txt](decryption.txt).
3. `scripts/compare.py <letter>` aligns our groups with his (`records.json`, field "Groups"), unit by unit ->
   [comparison.tsv](comparison.tsv). Every disagreement was looked at again on the scan at 2-8x and the verdict
   written in [verdicts.tsv](verdicts.tsv). For DCXXI.7.699.2 (faint red typing struck through in blue ink) we also
   used a red-minus-blue channel view to lift the blue strokes.
4. Our reading, word-divided, in [reading.md](reading.md) (Spanish with the cipher words in ⟦ ⟧, then our English);
   `scripts/split_reading.py` writes it per letter into `texts/<letter>_reading.md` and `_translation.md`.
   The cipher words alone, one run per line, are in `texts/<letter>_cipher.txt`; `scripts/count.py` counts them.
   `scripts/groups.py` writes `texts/<letter>_groups.txt` for `docs/_check_profile.py --measure`.

Counting: a word is a cipher word of our reading; a fragment that completes a clear word counts as one. A slip of the
writer (a group giving the wrong letter) is a hole unless a clear on the same sheet, pencil or typed over the run or
on a clear page, gives the right word; then it is counted as read (the clerk-slip rule of 28 Dec 2026) and marked
`{..}+`. The pencil and typed clears are by hands other than the writer's; their date is not established here, but
the typed violet clears of 7.675.1 and 7.679.1 and the "Chema" page of 7.674.1 look contemporary.

## Results per letter

Measured with `scripts/count.py` and `python docs/_check_profile.py --measure` (groups with `--drop-first --digits`,
cipher words with `--drop-first`).

| Letter | Date, route | Groups | Cipher words | Holes | Read share | State |
|---|---|---|---|---|---|---|
| DCXXI.6.614.1 | 27 Sept [1922], to "Chema" | 170 | 36 | 0 | 1.000 | read |
| DCXXI.6.620.1 | 2 Oct, E. to "81" | 26 | 6 | 0 | 1.000 | read |
| DCXXI.7.631.2 | 14 Oct, E. to "81" | 127 | 25 | 0 | 1.000 | read |
| DCXXI.7.632.1 | 14 Oct, E. to "W." | 246 | 64 | 0 | 1.000 | read |
| DCXXI.7.638.1 | 20 Oct, E. to "81" | 161 | 38 | 0 | 1.000 | read |
| DCXXI.7.647.2 | 30 Oct, E. to "81" | 164 | 42 | 0 | 1.000 | read |
| DCXXI.7.648.1 | 31 Oct, E. to "W." | 252 | 64 | 0 | 1.000 | read |
| DCXXI.7.648.2 | 31 Oct, E. to "81" | 497 | 142 | 0 (1 glossed slip) | 1.000 | read |
| DCXXI.7.656.2 | 6 Nov, E. to "81" | 65 | 14 | 0 | 1.000 | read |
| DCXXI.7.661.2 | México, 11 Nov, E. to "81" | 97 | 22 | 0 | 1.000 | read |
| DCXXI.7.664.2 | 14 Nov, E. to "81" | 39 | 10 | 0 (1 glossed slip) | 1.000 | read |
| DCXXI.7.674.1 | 23 Nov, "C." to "J." | 324 | 70 | 0 (2 glossed slips) | 1.000 | read |
| DCXXI.7.675.1 | 24 Nov, E. to "81" | 125 | 33 | 0 | 1.000 | read |
| DCXXI.7.679.1 | 28 Nov, E. to "81" | 186 | 50 | 0 (3 glossed slips) | 1.000 | read |
| DCXXI.7.687.2 | 6 Dec, E. to "Vicente" | 20 | 9 | 1 (+1 glossed slip) | 0.889 | read (short-text floor) |
| DCXXI.7.699.2 | 13 Dec, "Watson" | 87 | 25 | 3 | 0.880 | read in part |
| DCXXI.7.702.2 | 22 Dec, E. to "W." | 157 | 44 | 0 | 1.000 | read |
| DCXXI.7.706.1 | 25 Dec, E. to "81" | 284 | 96 | 1 | 0.990 | read |
| DCXXI.7.717.1 | 5 Nov, E. to "W." | 206 | 53 | 0 (2 glossed slips) | 1.000 | read |
| All | | 3,233 | 843 | 5 | 0.994 | |

Years in brackets are not on the sheets; 1922 is the year of his file and fits the stamps ("NOV 28 REC'D", "DEC 25
ANS'D"). The day of 7.699.2 reads 13 or 18 on the scan.

Content in short: news of risings for Félix Díaz (Texcoco, Oaxaca, Jalisco, the Isthmus), the men and generals ready
to rise and their numbers, money and the London negotiation through Pearson (7.706.1), the death of Murguía, rumours of
an American landing (7.699.2), and the state of the country (7.674.1).

## Transcription differences with his

3,238 aligned units: 3,194 agree; 29 differ in transcription; 7 unresolved; 5 are values ours only (from the pencil
hand); 3 are key cells (54, 58 twice) where his groups have no value; none reads from his transcription only.
After the recheck, every "transcription differs" verdict is ours (we kept our figure). In one more place,
DCXXI.7.687.2 unit 20, our first reading 31 was wrong and his 81 right; we corrected our transcription, so it now
counts as agreeing (the note in verdicts.tsv records it). Units counted differently,
not read differently: "1133" and "6941" typed without a hyphen, which we split and he keeps as one unit; a clear "ll"
and a clear "ch" in 7.632.1; the struck 31 in 7.648.2. The unresolved units (figure under a stamp, an overwritten
figure, a stroke or a pencil word) are 7.631.2 u122 (64/44, both A), 7.632.1 u55 (23/53), 7.647.2 u114 (stray 5/3),
7.699.2 u21 (93/53) and u39 (28/38/58), 7.717.1 u84 (17/26-27). Details per unit in comparison.tsv and verdicts.tsv.

## Remaining gaps

- DCXXI.7.699.2, the place after "en la zona de" - blocker: illegible; the first group is under a heavy blue stroke
  (28, 38 or 58), the rest gives -ORONEGRO.
- DCXXI.7.699.2, *zona* typed with 61 (E) for N, and *del* with 28 (T) for L - blocker: no-key-material; writer's
  slips, and the blue gloss at the foot paraphrases the passage in other words, so it does not give them.
- DCXXI.7.687.2, *mágica* typed MA-G-B-A - blocker: no-key-material; writer's slip, and the pencil over the run copies
  the letters as they stand.
- DCXXI.7.706.1, the second *Londres* typed with 51 (N) for E - blocker: no-key-material; writer's slip, no clear of
  the word found over it at 3x.
- The unresolved figures 7.631.2 u122, 7.632.1 u55, 7.647.2 u114, 7.699.2 u21, 7.717.1 u84 - blocker: illegible;
  under a stamp, overwritten, struck or under a pencil word. Only 7.699.2 u21 (LO or O in "por los") touches a word.

## Escalation

- [x] siblings: the 19 letters are the siblings; the Clave E letters of servin1923 (boxes 1-13) supplied the key; no
  further leaf of these files was needed for a value.
- [x] clear-pages: the pencil, typed violet and ink clears on the sheets read against the decode (the "Chema" page of
  7.674.1, the ink half-sheet of 7.702.2, the blue gloss of 7.699.2, the pencil P.D. of 7.706.1); they agree wherever
  both give sense and gave the values in key_local.tsv.
- [x] known-keys: the Clave E table of servin1923, unchanged; no other key of the fonds was needed.
- [n/a] print: the readings are George Lasry's (WWI Cipher Repository, Dec 2026), in hand; no printed edition of these
  letters is known to us, and none was searched for.
- [x] key-rebuild: seven values added from the pencil hand (key_local.tsv); no key cell changed.
- [x] retry: every unread group and every disagreement with his groups rechecked at 2-8x, with colour-channel views
  for 7.699.2; one error of ours corrected (7.687.2 u20).

## Transcription doubts

- 64/44 (DCXXI.7.631.2 u122) - read: 64 (A); checked: image, decode, transcription (his 44); both give A, unresolved.
- 23/53 (DCXXI.7.632.1 u55, under the CEHM stamp) - read: 23 (Z, diez); checked: image, decode, transcription (his
  53(?)); unresolved.
- 5/3 (DCXXI.7.647.2 u114, faint stray at a line end) - read: stray 5, no value; checked: image, decode, transcription
  (his 3(?)); a stray either way.
- 93/53 (DCXXI.7.699.2 u21, under a blue stroke) - read: 93 (LO, "por los"); checked: image, decode, transcription
  (his 53); unresolved.
- ?8 (DCXXI.7.699.2 u39, under a heavy stroke) - read: not read (28, 38 or 58); checked: image, decode, transcription
  (his 38(?)); open, a gap.
- 31/51, 33/53 (7.699.2, seven units) - read: N or O; checked: image, decode, transcription; the units are u2, u5,
  u35, u47, u56, u70 and u76, under strokes; figure open, the value agrees with his either way.
- 17 (7.717.1 u84) - read: 17 (PARA, "para impulsar"); checked: image, decode, transcription (his 26-27, SU);
  under a pencil "por" at a line start; unresolved.
- 6? (DCXXI.7.674.1 u123, overtyped at a line end) - read: stray, no value; checked: image, decode, transcription (his
  6(?)); left out.
- 81 (DCXXI.7.687.2 u20) - read: 81 (JEFE); checked: image at 8x, decode, transcription (his 81); our first 31 was wrong.
- The rest of the 29 transcription differences - read: ours; checked: image at 2-8x, decode, transcription (his
  groups); each verdict in verdicts.tsv.
