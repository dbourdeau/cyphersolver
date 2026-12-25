# LOG, alignment 1 J 865 (UTC)

English rendering of the local French log (original hash in `PROVENANCE.md`).

- 2026-12-21T16:40:20Z folder `alignment/` created; inputs copied into `frozen/` (consensus, both readers' numbers, clear text), sums in `frozen/SHA256SUMS` (identical to the originals, checked). Scripts first copied from the sibling folder for adaptation; no file of the sibling folder modified.
- Procedure deviation: a temporary copy made by mistake (`frozen/NOMBRES.txt`), a duplicate of reader A's file, was deleted with `rm`, against the working rule "no rm". No original file was touched.
- 2026-12-21T16:40:51Z `scripts/align_lib.py` adapted (separators " : " without "|", `~`, `&` to "et", joker `[2{4|6}]`, remarks ignored, clear text L1-L14); checked: 218 numbers in L1-L14 plus 4 in L15 = 222; feasibility counts from the inputs only (no measurement): L12-L14 = 41 numbers, 0 jokers, 32 seen in L1-L11 (24 distinct of 33), 72 distinct numbers in training.
- 2026-12-21T16:40:51Z start of the sub-test on L1-L11 (cross-validation, fixed parameters) to calibrate the criterion.
- 2026-12-21T16:41:01Z end of the sub-test (`sortie/subtest_cv.txt`): pooled M 0.444, controls max 0.181, C 0.75.
- 2026-12-21T16:41:22Z `PREREG.md` written and hashed (`PREREG.sha256`); feasibility: feasible; no measurement on L12-L14 before this point.
- 2026-12-21T16:41:22Z start of the single run of `scripts/run_mesure.py`; 2026-12-21T16:42:16Z end (code 0).
- 2026-12-21T16:42:26Z measurement finished (code 0), `sortie/` not modified afterwards; `KEY-PARTIELLE.tsv` generated afterwards (post hoc).
- 2026-12-21T16:42:47Z `RESULTAT.md` written; class: partial key, not validated; criterion not reached. `SHA256SUMS` generated (not published; replaced by `PROVENANCE.md`).
