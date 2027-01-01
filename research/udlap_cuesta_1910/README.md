# The cipher table of Porfirio Díaz and Manuel Cuesta Gallardo, November 1910 (UDLAP)

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*. Nine telegrams, first sheets only,
between President Díaz and Manuel Cuesta Gallardo in Guadalajara, 4 to 21 November 1910. The cipher uses two-digit numbers, mixed with words in clear.

**Status: the texts were already known.** The UDLAP record of each telegram prints its text ("Contenido"). This folder adds no new text. It adds a table of
numbers and letters, and a test of that table on three telegrams that carry no letters of the time. All the work was done by AI models (Claude);
**no person has checked it.** No image is copied here.

## Result

The table comes only from six telegrams from Cuesta Gallardo, where a clerk of 1910 wrote a letter under each number. It was frozen, then applied once to each of
three telegrams from Díaz, which have no such letters, and compared with the text of the UDLAP record.

| Folio | Date, 1910 | Numbers | With a value in the table | Right | Share | Best of 200 shuffled tables | Needed | Margin | Outcome |
|---|---|---|---|---|---|---|---|---|---|
| 4327 | 11 Nov | 94 | 83 | 83 | **1.0000** | 0.3855 | 71 | 12 | reached |
| 4338 | 12 Nov | 78 | 76 | 75 | **0.9868** | 0.4079 | 65 | 10 | reached |
| 4427 | 15 Nov | 21 | 20 | 20 | **1.0000** | 0.4500 | 17 | 3 | reached |

The criterion, fixed beforehand: a share of at least 0.85, and at least 0.30 above the best shuffled table, on at least 12 places. The shuffled tables have the
same numbers with the letters permuted, and get the same alignment. Numbers without a value are left out of the share.

**Stricter counts**

| Folio | Distinct numbers right | Established numbers only | Cipher words given whole by the table alone |
|---|---|---|---|
| 4327 | 37 of 37 | 83 of 83 | 10 of 18 |
| 4338 | 35 of 35 | 73 of 74 | 14 of 17 |
| 4427 | 18 of 18 | 20 of 20 | 3 of 4 |

Over the three sheets the table alone gives 27 of 39 cipher words (`words.tsv`). That is far below 95%, so by the table alone these telegrams are **decoded, not
read**. The other words lack one or more letters that the frozen table does not have (b, j, z, and some numbers for h, l, p, q, v), except one, discussed next.
The record of the same telegram supplies every word; that is known text, not a result of ours.

## The table

`key.tsv` has 53 numbers: 44 established (the same letter at two or more places) and 9 weak (one place: 27, 41, 58, 73, 75, 77, 85, 87, 95).
The six training sheets are folios 4210, 4249, 4293, 4344, 4348 and 4718, with 406 numbers. Of these, 316 were clear enough to be used, and one of the 316
disagrees with the table: a letter copied as *a* under 39, which is *e* eleven times.

## Facts, analysis, hypothesis

- **Fact.** In 4338, *a casas american_s*, the number is 53 in both copies and for the arbiter. 53 is *a* at all 15 usable places of the training sheets. The record prints *casas americanos*.
- **Analysis.** The telegram most likely says *casas americanas*, and the *o* looks like a slip in the record. We count the place as wrong all the same.
- **Fact.** The letters under 4210 have 73 = *a*, once. **Analysis.** 83 and 93 are *g*, so 73 is probably a slip of 1910 in *candidaturas*. The table was not corrected.
- **Hypothesis.** The table is a 3 × 10 grid, see below.

## Exploratory, done after the three tests

- **Half against half.** A table from 4210, 4249 and 4293 gives 136 of 136 on the other three glossed sheets; the reverse gives 164 of 165.
- **Grid.** The tens digits seem to fall in three rows, {1,2,3}, {4,5,6} and {7,8,9}, and the units digit gives the column. 21 cells are filled and 20 hold a single letter; the exception is
  73. Andrew Beling described this three-row form for other correspondents of Díaz (`targets/zuniga1910`, PR #5173, and PR #5221). We knew of it only after the tests.

  | Tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | 1, 2, 3 | q | | u | (z) | | | v | p | o | e |
  | 4, 5, 6 | | h | t | a | l | (b) | (j) | | f | m |
  | 7, 8, 9 | i | s | | g | r | ch | d | y | n | c |

  Letters in brackets come from the records of 4327, 4338 and 4427, not from the frozen table.
- **Numbers outside the table.** Eleven occur in the three telegrams (`extension_exploratory.tsv`). Six (17, 20, 26, 44, 51, 54; eight places) fall in a column that the table already fills, and
  all six agree with it. The other five (33, 45, 46, 55, 65) are known only from the records.
- **Other tables.** We compared 22 tables of `targets/` that share at least 20 numbers with this one. None is the same. The closest are `bravo1910` and `gordillo1911`, with
  6 of 49 values in common. `ahumada1910`, for Governor Ahumada in the same city and year, has 2 of 48; `gomez1910` has 2 of 42; `berriozabal1896` has 3 of 20.

## Earlier work

- **UDLAP** publishes the text of all nine telegrams. The record of 4293 also prints the reply, which is the text of 4327.
- **`targets/ahumada1910`** (Andrew Beling, PR #5221) concerns the outgoing governor, names Cuesta Gallardo as his successor and works with another table.
- We found neither this correspondence nor these nine folios in `targets/`, `research/` or `catalogue.json` (main at a0e38f9b505, 31 December 2026).
- **Not searched:** printed works, the internet, DECODE, and open pull requests.

## How it was made

1. The protocol was hashed before any image was opened (SHA-256 `9314effc555dcf39e03849365bf72debc68b5523cae550ec113c1459e4c4ecf8`).
2. Two copyists and an arbiter, all new AI agents, worked on each sheet from crops without heading, folio, names or date. For the three test sheets the two copies agree on all 193 numbers. For the
   training sheets they differ on 13 of 406 numbers and 68 letters; the arbiter decided, and places marked uncertain were left out.
3. The table was frozen (SHA-256 of the original file `52610769385eb80d09caba9c1cdd55d04a053e4dc8b528108f4ebf1b734e4ed2`; `key.tsv` is the same table with English headings).
4. Only then were the records of the three test telegrams opened, and each test was run once.

## Limits

- The agent that ran the work saw all nine images, including the numbers of the test sheets, before the table was frozen. The table is built by a script from the arbiters' copies.
- The training record 4293 contains the text of 4327. It was opened after the table and the measuring script were frozen, but before 4327 was measured.
- The copyists saw the Spanish words in clear and the letters of 1910, so numbers and letters are not independent of each other on the glossed sheets. All agents are Claude models and may share habits.
- The alignment pays for the clear words between cipher passages. On the training sheets this misplaced a few numbers. A second alignment that uses the clear words as anchors gives the same counts
  on the three tests. It decides nothing. `record_letter` in `pairs.tsv` follows it; one place differs, number 44 at place 64 of 4327, which has no value in the frozen table.
- Second sheets were not available for the training telegrams.

## Files

`pairs.tsv` one line per number · `key.tsv` the frozen table · `words.tsv` the cipher words · `clear.tsv` the text of the three UDLAP records ·
`extension_exploratory.tsv` · `replay.py` recounts the figures: `python3 -I -B replay.py`. It checks five of the table comparisons where `targets/` is present.

Records: `https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4327&period=1910-11`, with the folio as `key`.

Prepared with Claude agents, for Brice Dudout.
