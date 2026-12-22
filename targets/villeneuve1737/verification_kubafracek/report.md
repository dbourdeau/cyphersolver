# Independent blind verification of `villeneuve1737` (BnF Français 22225)

- **Target:** Louis-Sauveur, marquis de Villeneuve to Jean Otter, 29 June and 19 August 1737 (`targets/villeneuve1737`)
- **Archive credit:** Bibliothèque nationale de France, Département des manuscrits, Français 22225
- **Gallica:** <https://gallica.bnf.fr/ark:/12148/btv1b525150814>
- **OpenAPI IIIF v3 scans inspected:**
  - Letter 1 (29 June 1737): `f310` (fol. 143r, clear opening), `f311` (fol. 143v, cipher lines L01–L18), `f312` (fol. 144r, cipher lines L01–L15)
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f310/full/max/0/default.jpg`
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f311/full/max/0/default.jpg`
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f312/full/max/0/default.jpg`
  - Letter 2 (19 August 1737): `f314` (fol. 145r, interleaved clear/cipher), `f315` (fol. 145v, interleaved clear/cipher), `f316` (fol. 146r, interleaved clear/cipher)
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f314/full/max/0/default.jpg`
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f315/full/max/0/default.jpg`
    - `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b525150814/f316/full/max/0/default.jpg`
  - Adjacent folios checked for boundaries: `f309` (preceding letter closing), `f313` (fol. 144v, blank verso), `f317` (fol. 146v, blank verso), `f318` (fol. 147r, 17 October 1737 clear letter).
- **Date:** 22 December 2026
- **Contributor & disclosure:** Jakub Frąckiewicz (`kubafracek`), AI-assisted verification with `Gemini Neon High`; no human palaeographer check.
- **Blind-order caveat:** The blind transcription (`blind_transcription.txt`) was produced from the BnF IIIF scans before `targets/villeneuve1737/` was added to the sparse checkout or opened, then frozen with Unix LF (`\n`) line endings and hashed. Because the LF SHA-256 digest is first published together with the comparison result in this pull request, the blind order rests on our own record.

## Frozen blind transcription

- File: `targets/villeneuve1737/verification_kubafracek/blind_transcription.txt` (protected by `.gitattributes`: `blind_transcription.txt -text`)
- Size: 6,327 bytes (Unix LF, zero CR bytes)
- LF SHA-256: `fd7aac888f154d22588c6b160d2a3220269f534357b86c683b283314b48563f7`
- Replay & comparison script: `targets/villeneuve1737/verification_kubafracek/compare_blind_kubafracek.py` (stdlib only)

## Summary of replay & match rates

The repository holds George Lasry's reconstructed key images (`lasry/report/images/key_1.png`, `key_2.png`, `key_3.png`) and full deciphered text (`lasry/report/readable.md`, with cipher passages in bold across 16 spans on 5 folios), but not his raw numerical transcription file. Replaying every blindly transcribed token through Lasry's published key table and aligning the decoded output against all 16 bold cipher spans of `lasry/report/readable.md` yields:

| View / Folio | Letter | Cipher spans | Aligned numeral match | Notes |
| --- | --- | ---: | ---: | --- |
| `f311` (fol. 143v) | 29 June 1737 | 1 | **206 / 206 (100.00%)** | Exact character match (564 / 564 chars) |
| `f312` (fol. 144r) | 29 June 1737 | 2 | **154 / 155 (99.35%)** | 1 blind slip (`L05 tok2`: `192?` vs `112`) |
| `f314` (fol. 145r) | 19 August 1737 | 4 | **141 / 141 (100.00%)** | Exact character match (391 / 391 chars) |
| `f315` (fol. 145v) | 19 August 1737 | 4 | **135 / 135 (100.00%)** | +1 extra blind token (`11?` under `388`); 2 underline diffs (`133_`, `455`) |
| `f316` (fol. 146r) | 19 August 1737 | 5 | **176 / 178 (98.88%)** | 1 genuine discrepancy (`L10 tok4`: `36` vs `96?`); 1 ambiguous digit (`L11 tok11`: `397` vs `337`) |
| **Total** | **Both letters** | **16** | **812 / 815 (99.63%)** | **0 unaccounted diffs across all 2,227 chars** |

Headline script-verified figures (`compare_blind_kubafracek.py`):

- **Aligned cipher-element match (numeral level):** `812 / 815 = 99.63%`
- **All blind tokens (counting the extra sublinear mark `11?` on `f315 L09` as an insertion):** `812 / 816 = 99.51%`
- **Strict numeral + underline/diacritic match (also counting `133_`, `455_`, and `388^^`):** `809 / 815 = 99.26%`
- **Replay closure:** 0 unaccounted character differences across all 16 cipher spans (2,227 normalised characters) after accounting for the 4 documented token divergences (plus standard 18th-century `i`/`j` equivalence for `6` in `que j'auray` on `f312 L13`, and Lasry's collapsing of the two consecutive unidentified codes `519 201` on `f316 L18` into a single `?` in `readable.md`).

This independent verification confirms George Lasry's 815-element count, key reconstruction, and full reading across all five cipher folios (`f143v`, `f144r`, `f145r`, `f145v`, `f146r`), while flagging two genuine ink discrepancies in Lasry's key/reading for maintainer review.

## Mismatch table & zoomed-ink adjudication

Every token-level and underline/diacritic divergence was adjudicated on raw 5×–6× crops of the BnF IIIF scans (no overlay). Existing target files (`lasry/*`, `NOTES.md` scores, `profile.json` `reading_review`) and the frozen `blind_transcription.txt` were left untouched.

### 1. Token-level divergences (4 positions)

| Location | Blind | Lasry key / text | Decoded context | 5×–6× ink adjudication | Verdict |
| --- | --- | --- | --- | --- | --- |
| `f312` (f144r) `L05 tok2` | `192?` | `112` = `com` | `Vous compties` (`571 112 640 526 191`) | Middle digit is a heavily inked/blotted `1` whose top serif formed a small round dot; `112` (`com`) fits the ink and context. | **Blind slip** (already flagged `?`) |
| `f315` (f145v) `L09 tok14` | `11?` | diacritic on `388` (`388^^` = `occasion`) | `en cette occasion ne nous missent` | Two tiny sublinear strokes sit directly beneath the final `8` of `388`, well below the baseline and smaller than baseline `11` (`d`). Removing this non-token diacritic restores the exact 815-element count. | **Blind slip** (already flagged `?`) |
| `f316` (f146r) `L10 tok4` | `36` | `96 ?` -> `plé[ni]potenciaires` | `les plé[ni]potenciaires` (`325 416 [36] 413 537 79 22 470 619`) | First digit has an open leftward upper hook, middle waist, and sweeping lower curve identical to the scribe's `3` in `325` (same line, two tokens left) and `394` (next line), and unlike the closed-oval `9` in `394` and `399`. Since `367` = `ni` (used on `f316 L11` and `L15`), `36` is **probably `367` with the final `7` left out** (an inference from the word), misread by Lasry as `96 ?`. | **Genuine discrepancy** (ink supports blind `36`; flag for maintainers) |
| `f316` (f146r) `L11 tok11` | `397` | `337` = `mi` | `congrés de Niemirova` (`138 367 10 [337] 472 550`) | Middle digit has a closed upper loop and sweeping down-left tail closely resembling the scribe's `9` in `399` (`f316 L14`), with only a slight upper-left pinch suggesting a hurriedly closed `3` (cf. `337` on `f315 L10`). Plaintext and historical context (Congress of Nemyriv / Niemirów, Aug. 1737) require `337` (`mi`). | **Blind slip** (maintainers' AI review, 22 December 2026: the scan has `337`) |

### 2. Underline / diacritic divergences (2 positions)

| Location | Blind | Lasry key / text | Decoded context | 5× ink adjudication | Verdict |
| --- | --- | --- | --- | --- | --- |
| `f315` (f145v) `L02 tok13` | `133_` | `133` = `cour` -> `decourvrir` | `pu decourvrir` (`414 138 133_ 573 306`) | Unmistakable bold diagonal underline beneath the final `3` of `133`, identical to the truncation underlines on `46_` (`ave` from `46` = `avec`) and `48_` (`avoi` from `48` = `avoir`). Dropping final `r` gives `133_` = `cou`, producing standard French **`decouvrir`** rather than `decourvrir`. | **Genuine discrepancy** (ink supports blind `133_`; flag for maintainers) |
| `f315` (f145v) `L07 tok12` | `455` | `455_` = `pou` | `vous pouves` (`571 455_ 551 619`) | Clear diagonal underline beneath the final `5` (coupled with the following separator dot, it was misread in the blind pass as a semicolon). | **Blind slip on diacritic** |

## Decode & open-code notes

- **Consistent underline behaviour:** All 11 underlined code numbers recorded in our blind pass (`46_`, `47_`, `48_`, `133_`, `432_`, `466_`, `489_`, `537_`, `570_`, `572_`, `601_`) plus `455_` appear with visible sublinear strokes in the manuscript ink; in `46_` (`ave` vs `46` = `avec`), `48_` (`avoi` vs `48` = `avoir`), and `133_` (`cou` vs `133` = `cour`), the stroke truncates the final letter of the base nomenclator entry.
- **Confirmed open codes on `f316` (fol. 146r):**
  - `659` (`f316 L16 tok2`): visually confirmed as `659` (`? a été deposé & le Kiaya etranglé`). Because `f316 L15–L16` spells `vi-d-di-n` (`552 11 139 2`), `659` stands alone as the subject of `a été deposé` (historically the Ottoman Grand Vizier, deposed in August 1737 alongside the strangling of his Kâhya, though `key_3.png` leaves `659` as `?`).
  - `519` and `201` (`f316 L18 tok4–5`): visually confirmed as `519 201` (`qui on leur donnera pour ? ?`, collapsed to a single `?` in `readable.md`; `519` sits alphabetically between `518 = st` and `520 = sujet`).
- **Editorial brackets in `readable.md`:** Every bracketed supplement in Lasry's `readable.md` (`conn[oistre]`, `renouvel[e]r`, `pré[s]sen[t]ir`, `un[e]`, `pré[s]cris`, `conn[oiss]ance`, `conn[ois]`, `dispos[é]`, `[le] Roy`, `plu[s]`) corresponds to an actual omission in the enciphered numerals verified directly against the manuscript scans.

## Transcription doubts

Ten tokens carried a `?` doubt flag in the frozen `blind_transcription.txt`:

1. `f311` (f143v) `L17 tok1` (`321?` -> `li` in `felicitation`): slightly closed top loop on `3`, confirmed as `321` by identical passage on `f314 L15` and replay.
2. `f312` (f144r) `L02 tok7` (`138?` -> `de` in `decideres`): open middle digit looked close to `9`/`3`; confirmed `138` (`de`).
3. `f312` (f144r) `L05 tok2` (`192?`): **blind slip**; 5× crop confirms blotted `112` (`com` in `compties`).
4. `f312` (f144r) `L07 tok7` (`373?` -> `ner` in `perfectionner`): final `3` lacked a descender unlike `9`; blind reading `373` confirmed.
5. `f312` (f144r) `L07 tok9` (`319?` -> `la`): curved middle `1` looked close to `2`; blind reading `319` confirmed.
6. `f312` (f144r) `L12 tok9` (`138?` -> `de` in `deves`): open middle `3` looked close to `9`; blind reading `138` confirmed.
7. `f314` (f145r) `L14 tok3` (`492?` -> `si` in `sonder si`): looped cursive `2` looked close to `0`; blind reading `492` confirmed.
8. `f315` (f145v) `L09 tok14` (`11?`): **blind slip**; 5× crop confirms sublinear double-caret diacritic beneath `388` (`occasion`), not a separate `11` (`d`).
9. `f316` (f146r) `L14 tok5` (`432?` -> `part` in `de la parte`): cursive `2` resembled `8`; blind reading `432` confirmed.
10. `f316` (f146r) `L15 tok12` (`138?` -> `de` in `siege de Viddin`): middle `3` resembled `9`; blind reading `138` confirmed.
