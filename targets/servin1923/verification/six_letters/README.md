# Six more "Clave E" letters: checks, 23 Dec 2026

**Order.** Protocol, key and script were hashed before any scan was opened, but after the CEHM record summaries had been read. Then the first copy, two second copies, and last a single run of the key. `MANIFEST.sha256` has the hashes and the times.

**The copyist knew the table** and saw the period notes on the sheets. Some values were recognised by eye while copying (14, 21, 82, 87, 92). The second copies are by two agents of the same model who had no key; they saw the period notes too.

**Copies.** 942 of 946 groups agree, letters typed in clear inside a run included (`compare.py`). The second copy leaves a figure open in the other four; they are "?" in `tx_six.tsv`, the text measured. Three more figures are open in both copies.

**Result** (`result.txt`, `count_frozen.py`). Score per letter triple, best of 1,000 shuffled keys, and words clean with the key as frozen. Bar: above all controls and 0.80 of the words.

| Letter | Groups | Score | Best control | Words clean, frozen key | Verdict | Period notes on the sheet |
|---|---|---|---|---|---|---|
| DCXXI.1.115.2 | 361 | -3.216 | -3.557 | 94 of 101 (0.931) | pass | none |
| DCXXI.2.144.1 | 173 | -3.292 | -3.544 | 27 of 34 (0.794) | score passes, words just below | two runs of 22 |
| DCXXI.2.206.1 | 54 | -3.667 | -3.706 | 15 of 17 (0.882) | pass, narrow | all runs |
| DCXXI.2.213.1 | 164 | -3.313 | -3.826 | 34 of 39 (0.872) | pass | most runs |
| DCXXI.3.238.2 | 140 | -3.317 | -3.821 | 35 of 40 (0.875) | pass | nearly all runs |
| DCXXI.5.489.1 | 49 | -3.961 | -4.202 | 9 of 15 (0.600) | score passes, words below | nearly all runs |

The word count was made after the run, with the final word division.

**The period notes** (`notes_A.txt`, `notes_B.txt`) agree with the key wherever both are read. The second reader found the tiny pencil letters of DCXXI.2.213.1 weak evidence.

**Values changed or added after the test**
- 92 = MI, not M: the pencil note *militar* on DCXXI.2.213.1. It also mends four words of DCXXI.10.954.1 and two of the key letter.
- 21 = X, not Ñ: *Oaxaca* and *Tuxtla* in the notes, *Mexico* in DCXXI.10.954.1. Its one place in the key letter (MONSE-21-OR) is then a slip for 32.
- 14 = SI: SI-E-T-E, with a period "7" beside it; PRE-SI-ON, SI-E-RR-A.
- 82 = MOVIMIENTO and 87 = ARMAS Y MUNICIONES: period notes, on DCXXI.2.206.1 and 3.238.2.
- 73 = Z: one place, ESFUER-73-O.

98 (once) and 99 (twice, DCXXI.1.115.2) have no value. 99 may be USTED.

**One change after the measure.** The hashed script, `measure4.py`, held a path on our own machine. That path was removed after the measure: `measure4_repo_path.py` is the same script, with only the path of its corpus changed to `research/latam_mexico/cehm_hits.json` (same SHA-256 as the copy used). It gives the same `result.txt`. The line for `measure4.py` in `MANIFEST.sha256` is the hash of the original, which is not published here.
