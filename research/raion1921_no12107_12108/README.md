# Catalogue 12107 and 12108 (RAION, 1 and 6 July 1921): one columnar transposition tried, no reading

Both messages stay open. We ran the kind of search that read their neighbours 12104, 12110 and 12111. It gives no Russian text. The tests below say how far this excludes that system. Made by a Claude Opus 5.6 agent for Brice Dudout, 27 December 2026; no person has checked it.

## What was searched

Texts: the two blind transcriptions of each message, `research/hunt_2026-12-22/wbh_a/transcripts/r24.pass[AB].txt` (12107, 190 letters) and `r26.pass[AB].txt` (12108, 178 and 177 letters). We did not look at the scans.

System: Russian in Latin letters under one irregular columnar transposition. Up to two edits were allowed, each one a lost letter or a letter too many.

| Widths | Edits | Message and pass |
|---|---|---|
| 5 to 32 | none | all four |
| 7 to 25 | one | all four |
| 5 to 30 | two | all four |

The first sweep, with the Cyrillic 4-grams of `targets/swet1921`, covered widths 5 to 30. The second used Latin-letter 5-grams made from Russian texts of the repository, without any RAION message. `PROTOCOL.md` was written and hashed before the first sweep, `AMENDMENT.md` before the second.

## Result

`results.tsv` has the best output for each width. None holds five connected Russian words, so rule (b) of the protocol fails for both messages. Scores are mean log10 per letter:

| | Best, no edit | Best, one edit | Best, two edits |
|---|---:|---:|---:|
| 12107 | -1.720 (width 32) | -1.848 (21) | -1.765 (30) |
| 12108 | -1.640 (30) | -1.631 (25) | -1.565 (30) |
| Known messages, same model: 12111; Krasin, 16 May | -1.041; -1.086 | | -0.974; -1.019 |

## Would the search have found it?

We enciphered or damaged known RAION texts and ran the same program.

| Test | Found |
|---|---|
| 178 letters of Voikov, 5 May, new random orders, widths 12 to 25, with 0, 4 or 7 percent wrong letters | 59 of 60 (the other in part) |
| Krasin, 16 May (width 19), 7 percent wrong letters and one letter lost, one edit allowed | 10 of 10 |
| The same with two edits allowed and a shorter search | 4 of 10 above 0.8 agreement |
| Width 28, 4 percent wrong letters, long search | 0 of 4 |
| Width 30, 4 percent wrong letters, long search | 3 of 4 above 0.8 agreement |

So one columnar transposition of 12 to 25 columns, in Russian, with at most one letter lost or added, is unlikely for either message. Narrower keys were searched too but not tested in this way. **Widths above 25 are not excluded.** Nor are:

- more than one lost or added letter, or a lost group;
- a double transposition, or a grid with blank cells;
- a language other than Russian: French, German, English and Italian were tried once on pass A, widths 5 to 30, no edit, with models made from word lists.

## Reservations

- Twenty shufflings of each message (pass A, no edit) were searched with less effort than the messages (40 starts against 100). One of 20 reaches the score of 12107, none that of 12108. For 12108, widths 19 and 25 stood out at first. With equal effort and ten new seeds they did not, and a longer search gave other orders with lower scores. We did not run shuffled controls for the searches with edits.
- The shuffled controls of the first sweep were stopped part way, once its outputs had shown no text.
- In 12108, *a* makes 13 percent of the letters and *o* 7, with no *g* and one *k* and one *p*. This is unusual for Russian. It may be chance in 178 letters, many numbers written in words, or another language.

## What could be tried next

- A letter-by-letter look at the scans, first at the groups without five letters: `oenins` and `suvv` in 12107; `venjca`, `renzze`, `bsiive`, `enqsbr`, `rcdo` and the last group in 12108.
- Widths 26 to 35 with a stronger search.
- Double transposition.

## Files

`PROTOCOL.md`, `AMENDMENT.md`, `corpus.py` (writes the model's corpus from the repository), `lm5.c` (5-grams), `solve2.c` (the search), `results.tsv`.
