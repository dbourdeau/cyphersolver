# Clm 10399 no. 3 (12/22 October 1632): partial key from the period glosses

Status: key only, partial. The text is not counted as read by this project.

Source: Munich, Bayerische Staatsbibliothek, Clm 10399, no. 3 (old f. 44), MDZ bsb00116448, scan 23. A short Latin letter dated 12/22 October 1632 (received 20/30 October). Clear Latin around 15 runs of two-digit numbers, 87 groups in all. A period hand wrote the Latin meaning over every run.

Content (from the glosses): the writer must leave with the Chancellor for the King, who is at Schwabach; he sends a letter of the King of Bohemia "to our King", judged "imprudentissima et male accepta"; "Fit regi nostro iniuria". Writer and addressee are not established here.

## Files

| File | What |
|---|---|
| `transcription-clm10399-v23.tsv` | the 15 runs: groups, period gloss, aligned letters (one reading by one model) |
| `transcription-clair-v23.txt` | the clear text around the runs, runs shown as [n] |
| `key.tsv` | number to letter table rebuilt from the glosses (`mkkey.py`) |
| `lecture-clm10399-v23.md` | reading and open points |
| `CRITERION.md`, `SHA256-GEL-A.txt`, `GEL-A-date.txt` | criterion written and hashed before the calculation (28 Dec 2026) |
| `mesure.py`, `resultat-A.json` | the one measurement and its output |
| `mkkey.py` | rebuilds `key.tsv` from the transcription |

Run: `python3 -I -B mesure.py . ../../lang/lexicons/la.json.gz` (prints the JSON stored in `resultat-A.json`); `python3 -I -B mkkey.py .` (prints `key.tsv`). The line for `la.json.gz` in `SHA256-GEL-A.txt` is the repository lexicon `lang/lexicons/la.json.gz` (same SHA-256); it is not copied here.

## Measurement (hold out each run in turn, learn the table on the other 14)

No run lacks a gloss, so the key cannot be tested on unglossed text; the criterion was replaced by this rotation before any calculation. Bar: at least 0.85 and the best of 200 shuffled tables + 0.30.

| Table | Groups matching the gloss | Best shuffled | Result |
|---|---|---|---|
| Direct, number to letter (primary) | 62/84 = 0.738 (64/84 covered) | 0.119 | FAILED the bar |
| Homophones 24 apart, number mod 24 (secondary) | 75/84 = 0.893 | 0.179 | passes, not blind |

The direct table fails mainly on coverage: 20 of the 84 aligned groups have no value once their run is held out.

## Limits

- Not blind: the reader had seen the glosses and had noticed the spacing of 24 between homophones (e = 32, 56, 80; i = 25, 49, 73; r = 34, 58, 82) before writing the criterion. The secondary result tests internal consistency of key and glosses, not a new reading.
- One transcription by one reader (a model); no second independent transcription yet (open: groups 46/40 in run 6, 71/73 in run 8, ?6, 67, 38).
- 38 numbers have a value from groups read without doubt; two (24, 70) stay open; 46 stands for o and a, 71 for u and i; "nostro" has five groups for six letters.
- Writer and addressee not established; prior art on this letter not found in this repository (28 Dec 2026).
- Compared once with DECODE R4126 (Stockholm, Riksarkivet, "Chifferklaver_låda_II_24"), a hashed test with that table applied unchanged: 1 of 84 letters, no word read; its blocks of three numbers differ from the spacing of 24 here. No table of R4126 is reproduced; the images were viewed privately.
- Images of the BSB pages are not in this repository.
