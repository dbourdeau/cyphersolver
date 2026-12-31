# Verification files

`frozen/` holds the working files byte for byte. They are in French: `copie` = copy, `mesure` = measurement, `témoin` = control,
`clair avant / après` = clear text before / after, `remarque` = remark, SÛR = sure, RESTITUÉ = supplied, IRRÉSOLU = unresolved.

| file | what it is |
|---|---|
| `CRITERION.md`, `frozen/CRITERE.md` | the criterion, in English and as hashed |
| `frozen/copies/` | copies A and B (all pages), C and E (vol. 3 p. 169 and vol. 4 p. 46), with the copyists' remarks and page notes |
| `frozen/measure/` | agreement of A and B, agreed numbers, the measurement, the raw decode |
| `frozen/scripts/` | the scripts used (`lib.py`, `mesure.py` and `calage.py` hashed before the measurement) |
| `frozen/reader1_lecture_mots.txt` | first reader, word by word. Letters D1 to D13; D9a and D9b are the two copies of 8 June |
| `frozen/reader2_FICHE-2E-LECTEUR.tsv` | second reader, word by word, frozen before the comparison. Letters A to M; I1 and I2 are the two copies of 8 June |
| `HASHES.txt` | SHA-256 of the frozen files and when they were fixed |
| `check_texts.py` | rebuilds `transcription.txt`, `decryption.txt` and `words.tsv` from `frozen/` and compares |
| `remeasure.py` | repeats the measurement and compares |

No image and no crop is included.

## The measurement (run once)

| page | numbers | key | best of 200 controls | margin | verdict |
|---|---:|---:|---:|---:|---|
| all pages | 2715 | 0.918 | 0.497 | 0.421 | passes |
| vol. 2 p. 131 | 52 | 0.885 | 0.538 | 0.346 | passes |
| vol. 3 p. 50 | 106 | 0.906 | 0.491 | 0.415 | passes |
| vol. 3 p. 53 | 90 | 0.967 | 0.544 | 0.422 | passes |
| vol. 3 p. 81 | 192 | 0.917 | 0.510 | 0.406 | passes |
| vol. 3 p. 82 | 77 | 0.883 | 0.597 | 0.286 | **does not pass** |
| vol. 3 p. 168 | 219 | 0.895 | 0.511 | 0.384 | passes |
| vol. 3 p. 171 | 292 | 0.945 | 0.562 | 0.384 | passes |
| vol. 3 p. 289 | 244 | 0.943 | 0.508 | 0.434 | passes |
| vol. 3 p. 303 | 44 | 0.955 | 0.523 | 0.432 | passes |
| vol. 3 p. 325 | 441 | 0.896 | 0.512 | 0.383 | passes |
| vol. 3 p. 326 | 27 | 0.926 | 0.593 | 0.333 | passes |
| vol. 4 p. 45 | 410 | 0.905 | 0.505 | 0.400 | passes |
| vol. 4 p. 48 | 127 | 0.969 | 0.543 | 0.425 | passes |
| vol. 4 p. 53 | 70 | 0.914 | 0.471 | 0.443 | passes |
| vol. 4 p. 54 | 80 | 0.900 | 0.600 | 0.300 | passes, only just |
| vol. 4 p. 164 | 137 | 0.905 | 0.482 | 0.423 | passes |
| vol. 4 p. 167 | 107 | 0.953 | 0.542 | 0.411 | passes |

## The two readers

They classed 569 (second reader) and 573 (first reader) words as sure, both copies of 8 June included. 565 are sure for both and identical.
