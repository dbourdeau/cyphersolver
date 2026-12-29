# Clm 10399 no. 3 (12/22 October 1632): a letter in George Lasry's known table, with period glosses

Status: no write-up. The words in cipher are given by a decipherment of the time on the page. The key is known: it is the letter table George Lasry published for `rusdorff1625`. The text is not counted as read by this project.

Source: Munich, Bayerische Staatsbibliothek, Clm 10399, no. 3 (old f. 44), MDZ bsb00116448, scan 23. A short Latin letter dated 12/22 October 1632 (received 20/30 October). Clear Latin around 15 runs of two-digit numbers, 87 groups in all. A period hand wrote the Latin meaning over every run.

Content (from the glosses): the writer must leave with the Chancellor for the King, who is at Schwabach; he sends a letter of the King of Bohemia "to our King", judged "imprudentissima et male accepta"; "Fit regi nostro iniuria". Writer and addressee are not established here.

## The key is George Lasry's table

Three numbers for each letter, 24 apart. The same table is used in `rusdorff1625` (George Lasry, who published it), `rakoczi1632` (WAINUT), `rakoczi1632b`, `spens1626` (Viktor Kvant) and `haga1632`. We had not recognised it when this folder was first written; Daniel Bourdeau's review of PR #4788 pointed it out (28 December 2026).

**Check with the known table, unchanged** (`../haga1632/key.tsv`, two-digit rows): it gives the right letter for **83 of 87 groups**, and **11 of 15 words** come out whole. This is a test from outside the page: nothing was fitted to this letter. All 37 numbers that have a letter in `values_seen.tsv` and stand in that table have the same letter there.

| Run | Gloss | Known table gives | Letters |
|---|---|---|---|
| 1, 2, 4, 5, 7, 9-13, 15 | Regem, qui, est, Regi, proposita, et, male, accepta, Fit, Regi, iniuria | the same | all |
| 3 | Suabachij | sch_abachii | 10/11 |
| 6 | magna | mogna | 4/5 |
| 8 | imprudentissima | impru_entussima | 13/15 |
| 14 | nostro | nosto | 5/5, but a letter is missing |

The table also settles points that were open here: 24 = c and 21 = h, so run 3 is spelled *Schuabachii*; 70 = o, so the writer left out the r of *nostro*; 76 = d for the number not legible to us in run 8, which looks like 76 on the scan to the reviewer. The frozen transcription still has `?6` there, and the count of 83 does not include it.

**Still open:** 27 in *Suabachij* (no value in the table), 46 in *magna* (the table has o), 71 in *imprudentissima* (the table has u). Each may be a slip of the writer or a misread digit.

## Files

| File | What |
|---|---|
| `transcription-clm10399-v23.tsv` | the 15 runs: groups, period gloss, aligned letters (one reading by one model) |
| `transcription-clair-v23.txt` | the clear text around the runs, runs shown as [n] |
| `check_known_table.py` | applies the known table to the runs |
| `values_seen.tsv` | the numbers seen in this letter with the letter the gloss gives (`mkkey.py`); not a separate key |
| `lecture-clm10399-v23.md` | reading and open points, as first written |
| `CRITERION.md`, `SHA256-GEL-A.txt`, `GEL-A-date.txt` | criterion written and hashed before the first calculation (28 Dec 2026) |
| `mesure.py`, `resultat-A.json` | the first measurement and its output |

Run: `python3 -I -B check_known_table.py . ../haga1632/key.tsv`; `python3 -I -B mesure.py . ../../lang/lexicons/la.json.gz` (prints the JSON stored in `resultat-A.json`); `python3 -I -B mkkey.py .` (prints `values_seen.tsv`). The line for `la.json.gz` in `SHA256-GEL-A.txt` is the repository lexicon `lang/lexicons/la.json.gz` (same SHA-256); it is not copied here.

## First measurement, from the page alone (each run held out in turn, table learned on the other 14)

Made before the known table was recognised. Bar: at least 0.85 and the best of 200 shuffled tables + 0.30.

| Table | Groups matching the gloss | Best shuffled | Result |
|---|---|---|---|
| Direct, number to letter (primary) | 62/84 = 0.738 (64/84 covered) | 0.119 | FAILED the bar |
| Homophones 24 apart, number mod 24 (secondary) | 75/84 = 0.893 | 0.179 | passes, not blind |

The direct table fails mainly on coverage: 20 of the 84 aligned groups have no value once their run is held out. The secondary test is not blind: the reader had seen the glosses and noticed the spacing of 24 first.

## Limits

- One transcription by one reader (a model), who had the glosses in view. The maintainers compared the runs with the scan; no person has checked the transcription.
- Writer and addressee not established.
- Compared once with DECODE R4126 (Stockholm, Riksarkivet, "Chifferklaver_låda_II_24"), a hashed test with that table applied unchanged: 1 of 84 letters, no word read. No table of R4126 is reproduced; the images were viewed privately.
- Images of the BSB pages are not in this repository.
