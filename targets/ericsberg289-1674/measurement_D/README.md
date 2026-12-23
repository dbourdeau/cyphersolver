# measurement_D: one pre-registered measurement on the glosses of 18 November 1674

This folder is the working folder of the measurement, byte for byte as it was run (written in French). The English account, with the result and its limits, is in `../NOTES.md`.

- `PREREG.md` (SHA-256 in `PREREG.sha256`): the protocol, written before the glosses of images 128-132 were loaded.
- `lib.py`, `apprendre_cv.py`, `bornes_D_sans_gloses.py`, `mesure_D.py`: the scripts (`python3 -I -B`). `apprendre_cv.py` learns the table from `inputs/` (training pages) and writes `sortie/table_apprise.json` and `sortie/apprentissage_CV.txt`. `mesure_D.py` is the one-shot run; it refuses a second run (it opens its output file in exclusive mode) and reads the glosses of 18 November from the working folder `lecture-D/` outside this repository, checking them against the hashes in `sortie/sha256_lecture_D.json`; the same files are in `inputs/*_APRES_MESURE.txt` (hashes identical).
- `inputs/`: the frozen reader files used for learning (images 109, 111, 112, 123, 126, 127), the numbers of images 128-132 with the glosses removed (used before the measurement), and the full files of images 128-132 saved after it (`*_APRES_MESURE.txt`).
- `sortie/mesure_D_brut.txt`: the raw output of the single run. `LOG.md`: dated log. `RESULTAT.md`: the result as written at the time.
- `SHA256SUMS` (frozen before the run) and `SHA256SUMS-apres-mesure` (after it).
