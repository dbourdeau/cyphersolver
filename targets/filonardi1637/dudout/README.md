# filonardi1637/dudout: frozen files, the two failed measures, the unvalidated key, the plate

Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents, 2 Dec 2026. Text files only: **no image, crop, thumbnail
or image link of the photographs is in this folder** (Carpentras, Bibliothèque-musée Inguimbertine, Ms 437; working
photographs, order SBM/26.[261], paid by Brice Dudout; the library's reuse form is not signed). View file names and
local paths that appear inside frozen files and scripts only identify which photograph was read on our side; the
photographs themselves are not published.

**The key in this folder is UNVALIDATED**: both of its pre-registered held-out tests failed (v1 0.564; v2 0.693 with a
margin of +0.294, bar 0.85 and +0.30).

The frozen files are committed byte for byte as hashed, so they stay in French; this README is the English account.
The folder keeps the layout of our working folder `ms437/`, so the manifests check from here:

```
shasum -a 256 -c mesure-f188/MANIFEST-PREREG-f188-v2.sha256      # 15 OK (run from dudout/)
shasum -a 256 -c mesure-f87/MANIFEST-PREREG-f87-v1.sha256        # 7 OK  (run from dudout/)
cd transcription && shasum -a 256 -c MANIFEST-CHIFFRE-v1.sha256 MANIFEST-CLAIR-v1.sha256
cd test-f87      && shasum -a 256 -c MANIFEST-F87-CHIFFRE-v1.sha256 MANIFEST-F88-CLAIR-v1.sha256
cd holdout-f188  && shasum -a 256 -c MANIFEST-HOLDOUT-f188-v1.sha256
cd mesure-f87    && shasum -a 256 -c MANIFEST-RESULTAT-f87-v1.sha256
cd mesure-f188   && shasum -a 256 -c MANIFEST-RESULTAT-f188-v2.sha256
cd planche-0212  && shasum -a 256 -c REGLE-SELECTION-v2.sha256 ADDENDUM-PLANCHE-0212.sha256
```

RFC 3161 stamps (freetsa.org; only the hash was sent): `openssl ts -reply -in <file>.tsr -text`.

| file(s) | what | SHA-256 | freetsa (GMT, 2 Dec 2026) |
|---|---|---|---|
| `transcription/A_f92r_01-11.txt`, `B_f92r12-21_f92v.txt` (`MANIFEST-CHIFFRE-v1.*`) | blind transcription of ff. 92r-92v (2,667 digits), two agents with no key and no clear | `5009e307…6e20` (manifest) | 17:51:52 |
| `transcription/CLAIR-f93r-v1.txt` (`MANIFEST-CLAIR-v1.*`) | contemporary decipherment f. 93r | `2ef9b99d…9856` (manifest) | 18:09:40 |
| `test-f87/C_f87r.txt`, `D_f87v.txt` (`MANIFEST-F87-CHIFFRE-v1.*`) | blind transcription of ff. 87r-87v | `ab2b571e…70d8` | 18:29:41 |
| `test-f87/CLAIR-f88r-v1.txt` (`MANIFEST-F88-CLAIR-v1.*`) | contemporary decipherment f. 88r (abridged) | `ae352227…a0d4` | 18:30:44 |
| `mesure-f87/PREREG-f87-v1.md` + `cle/KEY-SYSA-v1.json`, `cle/alignement-apprentissage-v1.json`, `tools/m2.py`, `run_f87.py`, `cvit.py`, `segs.py` (`MANIFEST-PREREG-f87-v1.*`) | v1 pre-registration, key (66 tokens) and tools | `296e6199…06d9` | 18:43:22 |
| `mesure-f87/RESULTAT-f87-v1.md`, `.json` (`MANIFEST-RESULTAT-f87-v1.*`) | v1 result: 0.564 vs controls max 0.219, **FAIL** | `0ed1667f…8744` | 18:44:22 |
| `holdout-f188/E_f188r.txt`, `CLAIR-f188v-v1.txt` (`MANIFEST-HOLDOUT-f188-v1.*`) | held-out f. 188r (blind, agent E) and its decipherment f. 188v (agent R), frozen before key v2 | `c72c64a1…a51a` | 19:40:57 |
| `construction-f174/T_f174r.txt`, `CLAIR-f174v-v1.txt` | f. 174r and its decipherment (construction) | in the v2 manifest | |
| `mesure-f188/PREREG-f188-v2.md` + `cle/KEY-SYSA-v2.json` + `tools/v2/*` (except `fiche.py`) (`MANIFEST-PREREG-f188-v2.*`) | v2 pre-registration, key (75 tokens + 7 codes; `9ca56f07…e8e3`) and tools | `62b9b548…2142` | 19:59:41 |
| `mesure-f188/RESULTAT-f188-v2.md`, `.json` (`MANIFEST-RESULTAT-f188-v2.*`) | v2 result: 0.693 vs controls max 0.399 (mean 0.313), margin +0.294, **FAIL**; all 200 control scores and the raw decode inside | `3d109ae6…9e42` | 20:00:11 |

Command run once for v2: `python3 -I tools/v2/run_f188.py <ms437> mesure-f188/RESULTAT-f188-v2.json`.

## After the measure (not frozen before it)
- `fiche/LECTURE-notee-v2.md`, `.json` and `tools/v2/fiche.py`: the reading sheet (sure / {probable} / [restored] /
  ‹unresolved›), rules fixed before counting. `fiche/stream-f92-v1.txt` (`f255f913…1b19`) is the f. 92 cipher stream
  from the frozen blind transcription, so that `fiche.py` runs from this folder. Note: `tools/v2/data.py` (frozen)
  still names a scratch path of our session in its `SCR` constant; `fiche.py` does not use it.
- `DECODE-v2.txt`: the unedited output of key v2 on each cipher run of the four letters (taken from the sheet's JSON;
  nothing corrected).
- `ANALYSE-SYSTEME-A.md`: the first analysis (EM attack, failed), superseded once the null 6 was found; kept for the
  record.

## Blind sign plate (`planche-0212/`)
- `REGLE-SELECTION.md` (rule v2) with `REGLE-SELECTION-v2.sha256` (hashed 22:50:52 CET, before any answer) and
  `REGLE-SELECTION.sha256` (v1, 22:49:55 CET, before any thumbnail; `REGLE-SELECTION.md` and `scripts/make_spec.py`
  were revised for v2, so these two lines of the v1 file no longer match, as expected).
- `spec.json`, `spec-v2.json`, `scripts/` (code that cut the thumbnails on our side; the thumbnails are not published).
- `reponses-carpentras-ms437-0212.json`: Brice Dudout's answers (exported 21:58:12 UTC).
- `ADDENDUM-PLANCHE-0212.md` (+ `.sha256`): results. Controls 4/4; the 9 target digits all as transcribed; nothing
  changes.

## Key v3, decoder v3 and reading sheet v3 (3 Dec 2026; no measure)
- `cle/KEY-SYSA-v3.json`: key v2 plus the proposals of an independent reading by Fable (Anthropic API; 70 = la, 72 = da,
  78 = gli, 71 = a, 62 = men, 338 = Cardinal S. Honofrio, 282 = Ambasciatore, 341 and 314 = Signor), built by
  `tools/v3/build_key3.py`. UNVALIDATED and never measured.
- `tools/v3/m4.py` (decoder v3: character trigram model learnt on 93r, 88r, 174v only, as a ratio to the unigram model;
  62 read on the raw stream), `tools/v3/fiche3.py` (same classes as v2; a letter given only by a Fable value is
  {probable}), `tools/v3/dev3.py` (indicative in-sample comparison; it uses `tools/v2/data.py`, whose `SCR` constant
  points at our scratch copy of `fiche/stream-f92-v1.txt`), `tools/v3/LISEZMOI-v3.md` (method note in French, written
  before computing, with the one declared deviation).
- `fiche/LECTURE-notee-v3.md`, `.json` and `DECODE-v3.txt`. From this folder:
  `python3 -I tools/v3/fiche3.py . out.md out.json` reproduces the JSON byte for byte.
- Sure words (owner's rule of 19 Nov 2026, probable = hole): 654/1,141 = 57.3 % (v2: 55.6 %), by `tools/v3/mots_surs.py`
  into `fiche/MOTS-SURS-v3.json`. For reference only, sure + probable letters: 79.4 % (v2: 72.8 %). See `../NOTES.md`
  and `../reading.md`.
