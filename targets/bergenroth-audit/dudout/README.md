# bergenroth-audit — blind check of G. A. Bergenroth's printed decipherments (CSP Spain I, 1862)

Cross-cutting target, not one cipher: it measures how accurate the decipherments printed in *Calendar of State Papers,
Spain* vol. I are. Several catalogue entries and `targets/` folders treat those volumes as the "existing" solution
(e.g. 9, 507, 614, 615, 625, 1065, 1078, 2192; `puebla1495/1496/1506/1507`, `estrada1503`, …).

**Main finding** (`RESULTS.md`): Bergenroth's Spanish decipherments are reliable, with about 2.8 deviations per 100 ciphered words
(Wilson 95 % 1.7-4.5), almost all minor. The historically significant losses are mostly in the printed English abstract,
for example the omission of "por palabras de futuro" in the betrothal of Catherine of Aragon (10 Jan 1497).

## Files
- `RESULTS.md`: design, results, our own errors, recommendation.
- `deviations.tsv`: one row per deviation (class L/O/A/C, T separate, N not imputed; severity 1-3), plus the `estrada1503`
  misfiling credited to Daniel Bourdeau.
- `profile.json`: the standard profile. The `outcome.class` is "already solved"; there is no `reading_review`, because this is a verification and not a new reading.
- `frozen/`: everything frozen before the witnesses were opened:
  - the pre-registration (`PREREG.md`, `AVENANT-2.md`, `PORTIONS*.md`);
  - the keys (`K1-REGLES.md`, `K1-index.tsv`, `K1v2/`, and `K1v2.1/` with `AVENANT-3.md` for batch 2);
  - the blind readings (`D1`-`D5`: `transcription.tsv`, `lecture.txt`, `doutes.tsv`, notes);
  - the second blind readings (`L2/`, `L2b/`);
  - the two freezes (`FREEZE.md`, `FREEZE-2.md`) and their manifests.
  - The working files are in French; the readings are in 15th-century Spanish.
- `batch2/`: the second measurement batch (D6 = CSP I no. 133, D7 = no. 157). It contains:
  - its pre-registration (`PREREG-LOT2.md`, declarations, the frozen check scripts in `tools/`);
  - the blind readings (`D6/`, `D7/`) and second readings (`L2/`);
  - `FREEZE-3.md` and its manifest;
  - after the fingerprint was posted, the comparison (`comparaison/`).
  Witness transcriptions are not included; they can be supplied.

## Checking the freezes
The fingerprints on #1023 are the SHA-256 of `frozen/FREEZE-manifest.sha256` (5a0d3dde…) and
`frozen/FREEZE-2-manifest.sha256` (88b7f2a3…), and, for batch 2, of `batch2/FREEZE-3-manifest.sha256`
(062dfc7e…, comment 7262113169; `shasum -a 256 -c` inside `batch2/` verifies all 40 files, no redaction needed). Running `shasum -a 256 -c FREEZE-manifest.sha256` (and the same for
`FREEZE-2-manifest.sha256`) inside `frozen/` verifies every file except **8 files given as `*.redacted.*`**. These are
`D1`-`D5/doutes.tsv`, `D3/RAPPORT.md`, `D4/NOTES.md` and `D5/NOTES.md`: in them, local file paths to image crops were
replaced by `[local]/<file name>`, so their hashes no longer match. The unredacted originals are kept and can be supplied.
No archive images are included. The PARES images of AGS Patronato Real leg. 52 are publicly viewable at
https://pares.cultura.gob.es.

## Erratum
The frozen files give D3 as CSP I no. 153; on BHO the letter of 18 Aug 1496 is **no. 150**. The comparison was made on
the right letter.
