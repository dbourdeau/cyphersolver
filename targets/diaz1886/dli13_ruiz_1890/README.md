# Díaz (and Chousal) to Reyes, September and December 1890: seven telegrams with their clear text

CEHM-Carso, Fondo DLI, legajo 13, nos. 2524-2527, 2576, 2583, 2595. Scans:
`https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/13/N/1/DLI.13.N.1.000P.jpg` (rights reserved by CEHM; not in
git; `images.sha256`). 2576 is signed Rafael Chousal, the others Porfirio Díaz. Several concern Ruiz Sandoval.

Every one carries a clear text written at the time (page 2; on 2595, pencil on page 1), so **none of this is a new
reading**. What the folder adds is a check of `../KEY_FROZEN.tsv` on text the table was not built from, and some
values. `KEY_FROZEN.tsv` is not changed.

## Result

Criterion hashed before the groups were run against the table: `CRITERION.md`, `CRITERION.sha256`,
`python3 -I -B measure.py`, `result.txt`.

| Telegram | Code groups | Held by the 1886 table | Placed in the clear text | Best of 200 permuted tables | |
|---|---:|---:|---:|---:|---|
| DLI.13.2524.1 | 22 | 18 | 18 | 5 | reported only (under 20) |
| DLI.13.2525.1 | 11 | 7 | 6 | 3 | reported only |
| DLI.13.2526.1 | 38 | 32 | 30 | 10 | holds |
| DLI.13.2527.1 | 25 | 20 | 19 | 7 | holds |
| DLI.13.2576.1 | 38 | 31 | 29 | 11 | holds |
| DLI.13.2583.1 | 31 | 26 | 22 | 9 | **does not hold** (0.846 < 0.90) |
| DLI.13.2595.1 | 10 | 10 | 9 | 4 | reported only |
| All seven | 175 | 144 | 133 | 36 | holds |

The units not placed are words the clerk abbreviated (Ud., U.), verbs whose stem changes (tuvo, hizo, sirva, viene,
haré, pido), a *ya* the clear text leaves out, and two cases in 2583 that are our copying error: the page has
*manéjelo ... reducirlo*, and `clear_2583.txt`, as hashed, has "manéjela ... reducirla". With that corrected 2583
would place 24 of 26 (best permuted table 9). This was computed after the fact and does not change the verdict above;
the hashed file is left as it was.

The measure places values as substrings in order; it is lenient with short syllables, which is what the permuted
tables are for.

## Values

- `new_values.tsv`: 11 groups the table lacks, each the whole piece of clear text between groups already accounted
  for; the dictionary codes stand in alphabetical order with their neighbours (`bounds.txt`). Only 4461 *policia* has
  two witnesses; the other ten rest on one occurrence.
- `open.tsv`: what the clear text suggests but rule 1 of the criterion does not allow (mostly two unknown groups side
  by side), including 236, where the 1889-1909 extension proposes another value.
- Agreeing with proposals made from context in `../agp1p7_extension_1889_1909/new_keys.tsv`: 1860 *desear*,
  4980 *referir*, 4564 *presidente*, 174 *b*, 203 *ec*. Agreeing with `../dli13_1890/new_values.tsv`: 413 *v*
  (2524, 2525).
- Seen in passing: 1860 = *desear* fits the alphabetical order of the code; the frozen table's 1880 = *desear* does not
  (between 1867 *desempeno* and 1899 *desierto*). Not investigated, not changed.
- `decryption.txt` (`python3 -I -B decode.py`) marks where each value comes from.

## Limits

Not blind: the reader had read the clear texts, and had the frozen table on screen, before typing the groups. One
transcription pass, no second reader. The group written 8056 in 2524 is kept as seen.
