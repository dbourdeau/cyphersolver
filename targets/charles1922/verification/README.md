# Checks, for charles1922, mina1922/junta_minutes_1921 and servin1923/letters_1922

**Order, 27 Dec 2026.** The five pages 3.272.2, 3.320.1, 3.324.2, 4.370.1 and 6.593.2 were copied; [PROTOCOL.md](PROTOCOL.md) and the copy ([transcription_frozen.tsv](transcription_frozen.tsv)) were hashed; then the key files were opened and [test.py](test.py) was run. **This is not a blind test**: the copyist had recognised Spanish words, and seen notes of the time, while copying. The hashes ([MANIFEST.sha256](MANIFEST.sha256)) were made on our own machine; there is no outside timestamp.

**Criterion 1, every DCXXI key of `targets/`** ([result_all_keys.txt](result_all_keys.txt)). 3.272.2 passes with the key of mina1922/ariza_letters. 4.370.1 and 6.593.2 fail with Clave E, although every sign has a value: the shuffled control is flawed for a key that holds whole words. 3.320.1 and 3.324.2 pass with none of them. The held key of `research/hunt_2026-12-23/mexico5` was not in this set; we had not found it yet.

**Criterion 2** ([PROTOCOL-2.md](PROTOCOL-2.md), [test2.py](test2.py), [result_criterion2_clave_e.txt](result_criterion2_clave_e.txt)) was written after the failure. It is post hoc.

**The Charles letters.** [key_charles.tsv](key_charles.tsv) was built from 3.320.1 and tried on 3.324.2 ([result_own_table.txt](result_own_table.txt)). Then the held key was found and applied unchanged ([key_berber_held.tsv](key_berber_held.tsv), [result_held_key_charles.txt](result_held_key_charles.txt)). 3.304.1 was added last: a rough machine reading had already matched it to the held key, and its clear stands on the page ([result_held_key_3.304.1.txt](result_held_key_3.304.1.txt)).

The word list is `targets/ballesteros1908/verification/lexicon_es_v1.txt`, unchanged. The manifest also names the key files tried, which are those of `targets/` at 55ad7a9c7ca. In the frozen copy, R and G in 3.272.2 stand for blurred signs, later read as E and 8.

## Criterion 3: DCXXI.3.305.1, 3.311.1 and 3.315.1 (30 Dec 2026)

**Not blind.** The author of the criterion had seen the pages and knew the published key before writing it. The two copyists did not have the key; they knew that the text is Spanish and saw the clear around the numbers. The hashes were made on our own machine, with no outside timestamp. All are AI agents of one model; no person has checked the copy or the reading.

Order: copies hashed; then the criterion, scripts, key, word list and merged copy hashed; then one run; then the results hashed ([FREEZE-3.txt](FREEZE-3.txt)). The files are the hashed bytes, in French, under other names:

| here | name in FREEZE-3.txt |
|---|---|
| [PROTOCOL-3.md](PROTOCOL-3.md) | CRITERE.md |
| [COPYISTS-3.md](COPYISTS-3.md) | transcriptions/CONSIGNE-COPISTE.md |
| [copy_A_3.tsv](copy_A_3.tsv), [copy_B_3.tsv](copy_B_3.tsv) | transcriptions/copie_A.tsv, copie_B.tsv |
| [transcription_3.tsv](transcription_3.tsv) | transcriptions/retenue.tsv |
| [calibration_3.txt](calibration_3.txt) | entrees/etalonnage.txt |
| [score_3.py](score_3.py), [measure_3.py](measure_3.py), [lexicon_3.py](lexicon_3.py) | scripts/score.py, mesure.py, lexique.py |
| [result_criterion3.txt](result_criterion3.txt) | MESURE.txt |
| ../key.tsv, unchanged | entrees/key_depot.tsv |

The criterion in short: the share of decoded letters covered by the best division into words of the list (4 letters or more, or a fixed set of short function words). Shuffled keys: 200, seed 3012. Pass: at least 0.85, and at least 0.30 above the best shuffled key, on 3.311.1 and 3.315.1 together, in one run. The word list and the least length were set on 3.320.1 and 3.324.2, already read with this key. 3.305.1 is left out, because one file of the repository names it as a source of the key.

Result: 0.9635 against 0.3837. Pass.

[replay_3.py](replay_3.py) was written after the measure. It compares the two copies, rebuilds the merged copy and checks it against `../transcription.txt`. With the word list as an argument it also repeats the measure. The word list (LibreOffice es_MX, expanded by lexicon_3.py, joined with lexicon_es_v1.txt) is not in the repository because of its size and its own licence; its SHA-256 is in FREEZE-3.txt. The other files named there (captures, word sheet, working notes) are not included; the scans are linked, not copied. The word sheet counted 89 of 95 for 3.311.1; `scripts/decrypt.py` counts *ye* for *y de* as two words, so the folder gives 89 of 96.
