Status: read in part (first break via zero-parameter reuse of SALAMBO key prefix 70; 12/27 exact zero-repair words, 9 bracket-marked Morse repairs, 6 honestly marked doubtful spans; all four validation gates pass).

# Catalogue 12123 — Karakhan to Kopp, SALAMBO Radiogram 362 (27 November 1920)

- **Archive & shelfmark:** Central Military Archive (CAW-WBH), NDWP Division II, `I.301.8.660` part 6, PDF p. 34 (folio 614, intercept `2956` / `734`).
- **Indicator:** Opening Russian spelled-out digits `sem nol odin vosem tri` and closing digits `70183` (`XX = 70`, `LLL = 183`).
- **Key reuse confirmation:** Applying the 13-column irregular columnar transposition order `[8, 4, 5, 3, 0, 7, 12, 1, 6, 10, 11, 9, 2]` previously recovered on sibling Berlin-to-Moscow message `kopp1920no642` (Catalogue 11178, `SALAMBO 70109`) with zero free parameters immediately yields continuous Russian prose instructing Viktor Kopp regarding two valuable courier packages, Sokolsky, inventory correction, and reporting to A. M. Slivkin.
- **Credits:** Contributed by Feng-Yi (Hamilton) Wang (`agp1p7`) in collaboration with Gemini (AI).

## Transcription doubts

- **Group 16 (`rndup` vs `rudup`):** The Polish scribe consistently distinguishes `u` with a horizontal macron (`u-bar`) from unbarred `n`. In group 16, only the fourth letter carries the macron (`rndūp`), which yields `n` at row 5 col 7 (`dva eennyi`); both `n` and `u` are documented here.
- **Group 18 (`kksot`):** Initial double-loop letters read as `kk` (matching `otpravlennyi k...` at row 0 col 12 and `ku[r]qerok` at row 1 col 12).
- **Group 21 (`----d`):** Four unreceived Morse characters explicitly marked with four dashes by the Polish radio operator (`....d` in `page034.txt`, `????d` in `ciphertext.txt`). These four gaps fall vertically in column 1, rows 1-4.
- **Line 3 crossed-out `rd.`:** Two letters crossed out with diagonal strokes immediately before `rndup` are excluded from the 37 transmitted groups; excluding them yields exactly `36 * 5 + 3 = 183` cells, matching indicator `70183`.
- **Group 33 (`iekki` vs `iekhi`):** Third and fourth letters share identical tall ascender loops (`kk`), yielding exact `kak` at row 8 col 9.

## Remaining gaps

- **Courier surname (`xstivkr?ymx`, offsets 21-29):** Enclosed by SALAMBO proper-noun delimiters `x...x` and missing one letter in column 1 row 2; left honestly as `[?…]`.
- **Intermediate 35-letter clause (`adtnsbest?niiabrizpoor?oizanrskostq`, offsets 31-65):** Contains two missing column-1 letters (rows 3-4) and multiple Morse reception corruptions immediately preceding `dva [c]enny[h] sv[e]r[t]ka`; left honestly as `[?…]`.
- **Alternate recipient / destination (`ksikooskvnu`, offsets 133-143) and `tekk` (offsets 145-148):** Follows `zpt a` ("comma, but") and ends at a proper-noun closing delimiter `x`; left honestly as `[?…]` rather than speculating without a duplicate witness.

## Escalation

- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` and `SOLVED_CATALOGUE.md` for prior solutions or duplicate intercepts of radiogram 362 / nr. 9104 (none found).
- [x] Checked *Dokumenty vneshnei politiki SSSR*, Vol. III (`https://istmat.org/node/30106`) for a published Russian plaintext of Karakhan no. 9104 of 27 November 1920 (not published).
- [x] Checked sibling CAW-WBH `I.301.8.660` part 6 scans for a parallel Poznan or Torun typed copy of radiogram 362 (not present on adjacent folios).
- [ ] Check un-digitized CAW-WBH Oddzial II supplementary intercept volumes or AVP RF (Moscow) NKID outgoing telegram register for 27 November 1920 (nr. 9104) to resolve the four missing letters in group 21 and the garbled courier and recipient names.
