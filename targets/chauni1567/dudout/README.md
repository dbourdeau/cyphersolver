# chauni1567/dudout: frozen files and the single measure

Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, 2 Dec 2026. Text files only: **no image or derivative of
the photographs is in this folder** (Musée national et domaine du château de Pau, P.65.27.1; photographs
B. Lécussan; private study only). View names in the notes only identify which photograph was read.

The frozen files are committed byte for byte as hashed, so they stay in French; this README is the English account.

| file | what | SHA-256 | freetsa (GMT, 2 Dec 2026) |
|---|---|---|---|
| `transcription/RELEVE.txt`, `SIGNES.md` | blind transcription (1,463 cipher signs, clear passages in braces), sign inventory | `a45acf6f…` (RELEVE) | in the manifest |
| `KEY-v1.json` | key built on the recto only (44 entries) | in the manifest | |
| `LEXIQUE.txt`, `tools/lexique.py` | frozen word list (6,084 forms, Douais 1897 + the recto's clear) | in the manifest | |
| `PREREG-chauni-v1.md`, `tools/mesure.py` | pre-registration and scorer | in the manifest | |
| `MANIFEST-v1.sha256` (+ `.tsq`, `.tsr`) | all of the above | `8e8ba069…77460` | 12:50:40 |
| `RESULTAT.md`, `RESULTAT-v1.json` | the single measure: lexical cover 0.873 vs best control 0.787, **FAIL** | | |
| `transcription/RELEVE-BIS-v1.txt` (+ `SHA256-*.txt`, `.tsq`, `.tsr`) | blind re-reading of the doubtful lines on better photographs | `c786fd99…b1897` | 16:38:49 |
| `transcription/ADDENDUM-BIS-v1.md` (+ `SHA256-*.txt`, `.tsq`, `.tsr`) | position-by-position comparison and decisions | `aa9c5b2e…90c0` | 16:40:37 |

Checks: `shasum -a 256 -c MANIFEST-v1.sha256` (7 OK); `openssl ts -reply -in MANIFEST-v1.tsr -text`.

**Withheld:** `transcription/RELEVE-NOTES.md` (the blind transcriber's notes on doubtful zones) is listed in
`transcription/SHA256-RELEVE.txt` but is not committed, because it contains local working paths and image crop
coordinates. Its hash (`48ef38e5…ebd18f`) stands in `SHA256-RELEVE.txt`, so `shasum -c` there reports it as missing.

Command run once: `python3 -I tools/mesure.py KEY-v1.json transcription/RELEVE.txt LEXIQUE.txt --mesure`.
`tools/show.py` is a display helper. Values after the re-reading and the family key are in `../family-mapping.md`;
KEY-v1 is not changed.

## Blind sign plate (`planche-0212/`, reading aid, not a new test)
- `REGLE-SELECTION.md` (rule v2) with `REGLE-SELECTION-v2.sha256` (hashed 20:39:05 CET, 2 Dec 2026, before any answer)
  and `REGLE-SELECTION.sha256` (v1, before any thumbnail; the rule and two scripts were revised for v2, so those lines
  of the v1 file no longer match, as expected).
- **Withheld:** `spec.json`, `spec-v2.json` and `scripts/` are not committed: they hold crop coordinates of the private
  photographs and local paths. Their hashes stay listed, so check with
  `shasum -a 256 --ignore-missing -c REGLE-SELECTION-v2.sha256`. No thumbnail or image is published.
- `reponses-chauni-0212.json`: Brice Dudout's answers (exported 22:15:40 UTC); SHA-256 `63536274…a7ac5b1ac`, quoted in
  the addendum.
- `ADDENDUM-PLANCHE-CHAUNI-0212.md` (+ `.sha256`): results. Hidden controls 3/3. R31 n°28 and R34 n°5 are `inf` (b):
  "{brusler} {vif}" and "pourra il {bi}[en]" (+3 words); R28 n°1 and V02 n°1 undecided (unchanged). About 255/280,
  about 91 %: still read in part. KEY-v1 and the frozen files are not changed.
