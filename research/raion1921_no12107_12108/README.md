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

The first sweep, with the Cyrillic 4-grams of `targets/swet1921`, covered widths 5 to 30. The second used Latin-letter 5-grams made from Russian texts of the repository, without any RAION message. `PROTOCOL.md` was written and hashed before the first sweep, `AMENDMENT.md` before the second (`PROTOCOL.sha256`, `AMENDMENT.sha256`: the files made at that time, 17:05 and 17:07 UTC on 27 December 2026; they were left out of the first commit of this folder). The order rests on our own record.

## Result

`results.tsv` has the best output for each width. None holds five connected Russian words, so rule (b) of the protocol fails for both messages. Scores are mean log10 per letter:

| | Best, no edit | Best, one edit | Best, two edits |
|---|---:|---:|---:|
| 12107 | -1.720 (width 32) | -1.848 (21) | -1.765 (30) |
| 12108 | -1.640 (30) | -1.631 (25) | -1.565 (30) |
| Known messages, same model: 12111; Krasin, 16 May | -1.041; -1.086 | | -0.974; -1.019 |

## Would the search have found it?

We enciphered or damaged known RAION texts and ran the same program. Each trial is in `controls/trials.tsv`. The texts are in `targets/stomoniakov1921`: Voikov, 5 May 1921, is `decryption_m0505.txt` (its first 178 letters), Krasin, 16 May, is `decryption_m0516.txt`. `corpus.py` leaves that folder out except for its Wikipedia extracts, so neither text is in the model. Another telegram of Voikov (`targets/voikov1921`) is.

| Test | Found |
|---|---|
| 178 letters of Voikov, 5 May, new random orders, widths 12 to 25, with 0, 4 or 7 percent wrong letters | 59 of 60 (the other in part) |
| Krasin, 16 May (width 19), 7 percent wrong letters and one letter lost, one edit allowed | 10 of 10 |
| The same with two edits allowed and a shorter search | 4 of 10 above 0.8 agreement |
| Width 28, 4 percent wrong letters, long search | 0 of 4 |
| Width 30, 4 percent wrong letters, long search | 3 of 4 above 0.8 agreement |

So one columnar transposition of 12 to 25 columns, in Russian, with at most one letter lost or added, is unlikely for either message. The lost letter was tested at width 19 only, an added letter not at all. Narrower keys were searched too but not tested in this way. **Widths above 25 are not excluded.** Nor are:

- more than one lost or added letter, or a lost group;
- a double transposition, or a grid with blank cells;
- a language other than Russian: French, German, English and Italian were tried once on pass A, widths 5 to 30, no edit, with models made from word lists (`controls/languages.tsv`).

## Reservations

- Twenty shufflings of each message (pass A, no edit) were searched with less effort than the messages (40 starts of 100,000 steps against 100 of 150,000; `controls/shuffled.tsv`). One of 20 reaches the score of 12107, none that of 12108. For 12108, widths 19 and 25 stood out at first. We searched six widths again with equal effort and ten new seeds (`controls/same_effort_12108.tsv`). At width 19 two seeds of ten pass the best of the 20 shufflings, at 24 two, at 25 four, at 26 four, at 18 and 20 none. So 12108 scores somewhat above its shufflings at some widths, which we do not explain. A longer search at 19 and 25 without edits gave other orders with lower scores, -1.870 against -1.865 and -1.756 against -1.679 (`controls/long_12108.tsv`), and no text. We did not run shuffled controls for the searches with edits.
- The shuffled controls of the first sweep were stopped part way, once its outputs had shown no text. They are not filed. The outputs of the sweep itself are in `controls/first_sweep.tsv`; its program is not filed.
- In 12108, *a* makes 13 percent of the letters and *o* 7, with no *g* and one *k* and one *p*. This is unusual for Russian. It may be chance in 178 letters, many numbers written in words, or another language.

## What could be tried next

- A letter-by-letter look at the scans, first at the groups without five letters: `oenins` and `suvv` in 12107; `venjca`, `renzze`, `bsiive`, `enqsbr`, `rcdo` and the last group in 12108.
- Widths 26 to 35 with a stronger search.
- Double transposition.

## Files

`PROTOCOL.md`, `AMENDMENT.md`, `corpus.py` (writes the model's corpus from the repository), `lm5.c` (5-grams), `solve2.c` (the search), `results.tsv`; `PROTOCOL.sha256`, `AMENDMENT.sha256`.

`controls/` was added on 27 December 2026 after the first commit. Its tables were compiled from the outputs saved during the runs; nothing was run again. The one exception is `same_effort_12108.tsv`: those outputs were not saved, and the scores are copied from the session log. `make_voikov_trials.py` is the script that made the Voikov trials. The Krasin trials (11 places given a random letter, then one letter removed) were made by a one-off command that is not filed; `trials.tsv` gives their ciphertexts.
