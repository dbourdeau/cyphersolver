# grubbe1632/dudout: Brice Dudout's files (with Claude Opus 5.5 agents), 2 Dec 2026

| file | what |
|---|---|
| `transcription_260.txt` | image 260, cipher groups only, one line per manuscript line (38 lines, 766 groups); `?` = blotted group; interlinear and marginal additions are in `measure/TRANS-260.json` "notes", not in the lines |
| `gloss259_pairs.tsv` | the contemporary glosses over the first three cipher rows of image 259, code by code, with confidence |
| `key.tsv` | the working key: every code of 260 with its value, its source (gloss 259 / sign plate / Salvius 1633 hypothesis / sense / none) and its count |
| `decryption.txt` | the unedited decode of `transcription_260.txt` with `key.tsv`, line by line (L01-L38) |
| `reading_30oct1632.md` | our independent reading (Swedish, holes marked), English translation, count and conjectures not counted |
| `reading_after_sheet.md` | 3 Dec 2026: the reading corrected and completed after the archive's later decipherment sheet (images 262-264), **not independent**: every word taken from the sheet marked °, our six slips and the 15 words the sheet reads listed, aa / 9987 / 97 left open, English translation |
| `measure/` | the frozen files of the single pre-registered measurement (originals, in French, unchanged so the hashes check), the RFC 3161 timestamps (.tsq/.tsr) and `validation.txt` (English summary) |
| `fresh_test_261/` | 3 Dec 2026: the fresh test of `key.tsv` (as in commit 28afbb9612, copy `key-PR1187.tsv`) on the end of the letter (image 261) against the later decipherment sheet (images 262-264): transcription, sheet letters, pre-registration, script, result, RFC 3161 timestamps, `validation.txt` |
| `sign_check_0212/` | the blind sign plate: rule and its hash, specification, scripts, answers, answer-to-form mapping, `results.tsv`, README |

Line numbers L01-L38 are those of `transcription_260.txt`. The French working notes number 260's lines from 0
(their "l. 5" is L06 here).

Reproduce the measurement: `cd measure && python3 measure_g260.py` (writes nothing; compare with `MESURE-G260.txt`),
then `shasum -a 256 -c HASHES-TRANS-260.sha256 HASHES-PREREG-G260.sha256 HASHES-RESULTAT.sha256`.

No image is included: Riksarkivet R0000791 images 259 and 260 are cited by number (Public Domain Mark at the source).
