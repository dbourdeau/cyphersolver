# filonardi1637/dudout/v4: key rebuilt by full alignment, third failed test, sheet v5 (22 Dec 2026)

Brice Dudout (Europe chiffrée), with Claude Opus 5.6. Text only; the photographs were not opened for this step. The content is EXISTING (contemporary decipherments on the pieces). **The key is still UNVALIDATED.**

- `tools/al.py`, `al2.py`: every digit of ff. 92, 87 and 174 aligned with the contemporary decipherment; `alignement-v4.json` holds the counts by letter of the correspondence.
- `KEY-SYSA-v4.json` (from ff. 92, 87, 174 only), `tools/dec4.py` (decoder; settings chosen leaving one letter out: 0.877 / 0.776 / 0.741).
- `PREREG-f188-v4.md`, `MANIFEST-PREREG.sha256` (hashed locally 22 Dec 2026 00:46:05 UTC, before the run; no outside time stamp), `tools/run_f188_v4.py`, `RESULTAT-f188-v4.json`: one measure on f. 188, a page **already used once** for key v2. Agreement **0.808**, best of 200 permuted keys 0.491 (mean 0.386), margin +0.318. Bar 0.85 and +0.30: **FAIL** on the first count.
- After the measure: `tools/post188.py` aligns f. 188 itself; `KEY-SYSA-v5.json` = v4 plus ten codes read there. Never measured. `DECODE-v5.txt` is its unedited output (`|` = null, capitals = three-digit code), with the words not matched. `MOTS-SURS-v5.json`: words matched letter for letter (`tools/fiche5.py`), all pages in-sample for v5.

**One line changed after the run.** Line 4 of `tools/al.py` named a folder on the contributor's computer; it now takes this `dudout/` folder from the place of the script. `MANIFEST-PREREG.sha256` is left as it was hashed, so its line for `tools/al.py` (`3afdde59...`) no longer matches; the file here has SHA-256 `c5ac6ab4a22ed5abfa6654ce62dbe8fd78f7eb8b1de1203bc8a87ee39f5c24a1`. The other six files of the manifest match. Run again on 24 Dec 2026 with the new line, the tools give `alignement-v4.json`, `RESULTAT-f188-v4.json`, `KEY-SYSA-v5.json` and `DECODE-v5.txt` byte for byte.

To run them: copy `KEY-SYSA-v4.json` and `alignement-v4.json` to an empty folder and call the tools from there (`run_f188_v4.py`, then `fiche5.py`; `al2.py` writes the alignment). They write to the current folder.
