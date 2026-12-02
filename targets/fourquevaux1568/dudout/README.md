# fourquevaux1568/dudout: frozen files, the two measures, the key

Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, 2 Dec 2026. Text files only: **no image or derivative of
the photographs is in this folder** (Musée national et domaine du château de Pau, P.67.52.7.1-2; photographs
B. Lécussan; private study only). View names (e.g. `20261202_152255.jpg`) and positions in the notes only identify
which photograph was read; the photographs themselves are not published.

The frozen files are committed byte for byte as hashed, so they stay in French; this README is the English account.
Check: `shasum -a 256 -c MANIFEST-v2.sha256` (9 OK), `shasum -a 256 -c MANIFEST-v1.sha256`, and in `transcription/`
`shasum -a 256 -c SHA256-RELEVE-V2.txt`. RFC 3161 stamps (freetsa.org; only the hash was sent):
`openssl ts -reply -in MANIFEST-v2.tsr -text`.

## v2 (the validated key)
| file | what | SHA-256 | freetsa (GMT, 2 Dec 2026) |
|---|---|---|---|
| `PREREG-fourquevaux-v2.md` (+ `.sha256`, `.tsq`, `.tsr`) | pre-registration, written before the test portion was read | `5dc9aad7…acfb8` | 16:41:11 |
| `transcription/RELEVE-V2.txt`, `SIGNES-V2.md`, `RELEVE-V2-NOTES.md` | blind transcription of pp. 1-2 (3,321 signs, 60 labels), sign inventory, notes | `6ac32910…99cb` (RELEVE) | 17:26:59 (`SHA256-RELEVE-V2.*`) |
| `KEY-v2.json` | key built on P1-L01..L30 only | `861afff7…e58f` | 17:29:36 (`SHA256-KEY-v2.*`) |
| `TRAIN-V2.txt`, `tools/align_v2.py` | Douais's text for the training lines; alignment and vote | in the manifest | |
| `REF-V2.txt` | Douais's text for the test portion (OCR corrected by hand before the measure) | in the manifest | |
| `ADDENDUM-PREREG-v2.md` | deviations E1-E5, declared before the measure | in the manifest | |
| `MANIFEST-v2.sha256` (+ `.tsq`, `.tsr`) | all of the above + `tools/mesure_v2.py` | `773380b5…5bdc` | 17:30:17 |
| `RESULTAT-v2.json`, `RESULTAT-v2.md`, `DECODE-TEST-v2.txt` | the single measure's output | | |
| `MOTS-POSTHOC-v2.txt`, `tools/mots_posthoc_v2.py` | word-level description, after the measure, not decisive | | |

Command run once: `python3 -I tools/mesure_v2.py KEY-v2.json transcription/RELEVE-V2.txt REF-V2.txt --mesure`.
Result: agreement 0.8741 on 1,852 test signs; 200 permuted keys max 0.3085, mean 0.2742; **PASS**.

Deviations declared before the measure (`ADDENDUM-PREREG-v2.md`):
- E1: output file names changed to v2.
- E2: test lines P1-L31..L39 were read on a view of the first set of photographs, not on the second set as planned.
- E3: the blind transcriber found no constant dotted ʒ, double-barred ‡, stacked colon or c+ꝏ ligature; it split ꝏ into
  six forms and ʒ into four instead.
- E4: the orchestrating agent knew the v1 key and the clear of the training lines; it displayed no test line.
- E5: signs absent from training decode as "#".

After the measure, not changed: from about P2-L18 the transcription notes u/v as `Zh` (key: *ff*) instead of `Z`.
A blind sign plate (`planche-zh-0212/`, below) confirmed it at 16 of 17 places; the correction gives 284 exact words
instead of 277 but leaves the 23 misses (94.5 %; first count 25 and 94.0 %, two semicolons counted as words), which come from nomenclator codes unseen in training.

## v1 (failed, kept for the record)
`PREREG-fourquevaux-v1.md`, `KEY-v1.json`, `transcription/RELEVE-P1.txt`, `SIGNES.md`, `RELEVE-NOTES.md`,
`REF-HOLDOUT.txt`, `tools/mesure.py`, `MANIFEST-v1.sha256` (+ `.tsq`, `.tsr`, 11:56:44 GMT), `RESULTAT.md`,
`RESULTAT-v1.json`, `DECODE-HOLDOUT-v1.txt`. Key on p. 1 L01-L14, test on L15-L30: 0.800 vs best control 0.281,
**FAIL**. `transcription/RELEVE-BIS-v1.txt` and `ADDENDUM-BIS-v1.md` (stamped 16:38:50 and 16:40:51 GMT) are a blind
re-reading of L01-L02 on better photographs, made before the v2 pre-registration; its guess on the two ꝏ forms was
the wrong way round (see NOTES.md).

`tools/show.py` is a training-only display helper.

## Blind sign plate (`planche-zh-0212/`, after the measure, not a new test)
- `REGLE-SELECTION.md` (rule v2) with `REGLE-SELECTION-v2.sha256` (hashed 20:39:05 CET, 2 Dec 2026, before any answer)
  and `REGLE-SELECTION.sha256` (v1, before any thumbnail; `REGLE-SELECTION.md`, `make_spec.py` and `make_planche.py`
  were revised for v2, so those lines of the v1 file no longer match, as expected).
- **Withheld:** `spec.json`, `spec-v2.json` and `scripts/` are not committed: they hold crop coordinates of the private
  photographs and local paths. Their hashes stay listed, so check with
  `shasum -a 256 --ignore-missing -c REGLE-SELECTION-v2.sha256`. No thumbnail or image is published.
- `reponses-fourquevaux-zh-0212.json`: Brice Dudout's answers (exported 22:14:37 UTC); SHA-256 `192224ea…1db89`,
  listed in `ADDENDUM-PLANCHE-ZH-0212.sha256` under its local path `../_planches-reponses/`.
- `ADDENDUM-PLANCHE-ZH-0212.md` (+ `.sha256`): results. Hidden controls 3/3. Of 17 `Zh` labels tested in P2-L19..L35,
  16 are `Z`, 1 undecided. Corrected, the raw decode gives 284 exact words instead of 277, still 23 misses: 94.5 % (the addendum says 25 and 94.0 %: see the count correction in NOTES.md).
  The frozen transcription, key and measure are not changed.
