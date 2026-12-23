# Independent Blind Verification — `dupuy155` (`f77` / `fol. 41r`)

**Reviewer:** Jakub Frąckiewicz (`kubafracek`)
**Date:** 22 Dec 2026
**Target:** `targets/dupuy155` — Francesco Guicciardini? to Ferdinando I de' Medici, Grand Duke of Tuscany, 10 May 1597
**Archive credit:** Bibliothèque nationale de France, Département des manuscrits, Dupuy 155, fol. 41r (Gallica `ark:/12148/btv1b10034035f`, view `f77`)
**Gallica viewer:** <https://gallica.bnf.fr/ark:/12148/btv1b10034035f/f77.item>
**OpenAPI IIIF v3 image fetched:** `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b10034035f/f77/full/max/0/default.jpg` (`2136 × 2777` px anonymous `/max/`, 50% of full `4272 × 5555` px scan). Neighboring views `f78`–`f81` (`fol. 41v`–`43r`) were also fetched outside git to inspect letter extent.

> **AI disclosure:** This verification was AI-assisted using `Gemini Helium High` (orchestrated by `Gemini Neon`). No human palaeographer has checked the readings.

> **Blind-order caveat:** The blind transcription (`blind_transcription.txt`) was created, saved with strict Unix LF endings, protected via `.gitattributes` (`-text`), and hashed before `targets/dupuy155/` was added to sparse checkout or read. However, the blind order rests on our own record, since the LF SHA-256 digest is first published together with the verification result in this PR.

---

## Frozen Blind Transcription

- **File:** `targets/dupuy155/verification_kubafracek/blind_transcription.txt`
- **Protection:** `targets/dupuy155/verification_kubafracek/.gitattributes` (`blind_transcription.txt -text`)
- **LF SHA-256:** `49b3477d32923006181afa17ce786df23df27911c8f30cb2482357d712666a97`
- **Size:** `2657` bytes, `33` lines (7 comment lines + 26 cipher lines `L01`–`L26`), `1659` digits
- **Scope:** `f77` (`fol. 41r`, the primary listed view) cipher lines only. Folios `f78`–`f81` (`fol. 41v`–`43r`) continue the same interlinear cipher letter and are outside this blind transcription pass.

---

## Comparison Against Repository Baseline

The repository folder `targets/dupuy155/` holds **no** machine-readable ciphertext transcription. It holds George Lasry's reconstructed key (`lasry/report/images/key_2.png`: 41 codes — 20 letter signs, 19 nomenclator entries, 2 unidentified dotted codes `50.` and `60.`) and his reading (`lasry/report/readable.md`, bold = deciphered).

Running `python targets/dupuy155/verification_kubafracek/compare_blind_kubafracek.py` (stdlib only, without modifying the frozen blind file) verifies the LF SHA-256 and produces:

| Metric | Result |
|---|---:|
| Blind `f77` cipher lines | `26` |
| Total digits in frozen blind file | `1659` |
| Tokenized code groups (excl. `\| . , ' ^2`) | `937` |
| Groups carrying `?` or `X` doubt markers | `79` |
| Directly mapped by undotted base `key_2.png` | `835 / 937 = 89.11%` |
| Unmapped by undotted base key (incl. `X`, odd tails, dotted/misread pairs) | `102` |
| Raw undotted-key decode vs `lasry/report/readable.md` (`f41r`, letters only, `u=v`, `i=j`) | `809 / 1168 = 69.26%` (ratio `0.7768`) |

### Why raw undotted-key decode is 69.26% (and not ~99%)

The gap between the frozen blind decode and `lasry/report/readable.md` (`f41r`) comes from **two predictable blind-pass limitations**, not disagreement with the cipher system:

1. **Overdots were not encoded inline in the frozen blind file.** In this cipher, dotted digits represent nomenclator entries (`12.` = `Juan`, `19.` = `non`, `24.` = `questo`, `25.` = `quanto`, `26.` = `quel`, `30.` = `segnor`, `31.` = `Sua Maesta`, `32.` = `Vostra Altezza`, `50.` = unidentified, `60.` = unidentified). Without overdot markers in `blind_transcription.txt`, our script decoded those signs using their undotted base values (e.g., `32.` → `h` instead of `Vostra Altezza`, `30.` → unmapped instead of `segnor`, `19.`/`91.` instead of `non`).
2. **Systematic blind cursive digit confusions** (confirmed on `2×`–`3×` nearest-neighbor raw ink crops, no overlay):
   - **`8` ↔ `0`**: The scribe's `8` is a small, left-leaning loop very close to `0`, causing `83` (`che`) to be transcribed as `03`, `89` (`di`) as `09`/`69`, and `28` (`f`) as `20` in the blind pass.
   - **`37` ↔ `32`**, **`4` ↔ `9`**, **`2` ↔ `7`**, and occasional seam/vertical-bar (`|` vs `1`) splits.

All 26 cipher lines on `f77` align sequentially with `lasry/report/readable.md` (`f41r`) and with the contemporary interlinear Italian text directly above each line, confirming the correctness of Lasry's reconstructed key (`key_2.png`) across `f77`.

---

## Zoomed-Ink Adjudication (`2×`–`3×` raw crops from `f77.jpg`)

### 1. Identification of Lasry's two `?` marks on `f41r` (`50̇`)

| Location | `lasry/report/readable.md` | Raw cipher ink (`3×` crop) | Interlinear Italian on `f77` | Adjudication |
|---|---|---|---|---|
| `L06L` | `del medesimo di. ? Egli` | `26 27 5 1 34 0 \| 89 50̇ 27 29 33 1` | `del med.mo di. Egli` | **Unidentified dotted sign `50̇`** (`5` + dotted `0`) sits immediately after the full stop; **no word is missing**. |
| `L15M` | `che sono nati. ? Io replicai` | `83 5 0 36 36 22 42 1 \| 50̇ 1 0 39 22 37 33 1` | `che son nati. Io replicai` | **Same dotted sign `50̇`** sits immediately after the full stop; **no word is missing**. |

**Finding:** `50̇` (one of the two `?` entries in `key_2.png`) appears at **both** `?` positions in `f41r`, in both cases directly between a sentence-ending period and the start of the next sentence. It is very likely a **full-stop / sentence-break punctuation mark** (or post-period null), though this should be checked across `f78`–`f81` (`f41v`–`f43r`) before updating `key_2.png`.

### 2. Minor discrepancies in `lasry/report/readable.md` (`f41r`)

| Location | `lasry/report/readable.md` (also `lasry_excerpt_reading.md` where marked) | Raw cipher ink (`2×`–`3×` crop) | Interlinear Italian on `f77` | Adjudication |
|---|---|---|---|---|
| `L11L` | `confidente anbe le parti` *(also in excerpt)* | `22 26 22 36 23 27 33 27 37 22 39 42 1` (`ad anbe le parti`) | `ad ambe le parti` | **Genuine minor omission:** `ad` (`22 26`) is present in both the cipher and the interlinear text. |
| `L11R`–`L12L` | `a che fusse stato` *(also in excerpt)* | `L11R` ends `22` (`a`); `L12L` has `… 32 1 28 43 73 27` (`…hi fusse`) | `a chi fusse stato` | **Genuine minor discrepancy:** crisp short `1` (`i`), not `27` (`e`); ink supports **`a chi`**. |
| `L15L` | `che sono nati` | `83 5 0 36 36 22 42 1` (`che son nati`) | `che son nati` | **Genuine minor discrepancy:** no `0` (`o`) between `36` (`n`) and `36` (`n`); ink supports **`son nati`**. |

### 3. Places where `lasry/report/readable.md` matches the cipher over the interlinear gloss

These confirm that Lasry's `f41r` text reads the cipher itself rather than copying the contemporary interlinear Italian:

| Location | Cipher reading | Interlinear gloss | `lasry/report/readable.md` |
|---|---|---|---|
| `L01L` | `26 0 37 0` = `dopo` | `doppo` | `Dopo` (matches cipher) |
| `L01M` | `26 27 24 0 72 1 27 39 1` = `de corrieri` | `di corrieri` | `de corrieri` (matches cipher) |
| `L17M`–`L17R` | `1 36 26̇` = `in quel particolar.` | `in questo particolare` | `in quel particolar` (matches cipher) |
| `L23L` | `83 42 27 36 27 43 22` = `che teneua` | `de che teneua` | `che teneva` (matches cipher) |

---

## Transcription doubts

- **`L09R` (`principio`)**: one digit is heavily blotted/crossed out (`X` in blind file) right after `37` (`p`).
- **`L15R` (`sentito`)**: dark ink blot directly before `27 36` (`en`; `X` in blind file).
- **`L18R` (`altre volte`)**: small superscript `2` (`^2`) written directly above `42` (`t`), likely a scribal correction/clarification of the `2` in `42`.
- **`L19L` (`detto`)**: tall, darkened `d`-like overwritten stroke before `26 27 74 0`.
- **`L25R` (`persona`)**: ink blot directly after `39` (`r`; `X` in blind file).
- **`L03L`–`L03M`, `L04L`, `L06R`, `L10L`**: occasional low-contrast/ink-bleed digits marked `?` in `blind_transcription.txt` (79 of 937 tokenized groups carry `?` or `X`).
- **`60̇`** (the second `?` entry in `key_2.png`): not positively isolated on `f77`; check on `f78`–`f81` (`fol. 41v`–`43r`).
- **Remaining folios**: `f78`–`f81` (`fol. 41v`–`43r`) were not transcribed blindly in this verification; `f41v`–`f42r` in `lasry/report/readable.md` and the un-transcribed pages `f42v`–`f45r` remain outside this check.

No existing repository files (`lasry/report/readable.md`, `lasry_excerpt_reading.md`, `key_2.png`, scores, or `reading_review`) were modified.
