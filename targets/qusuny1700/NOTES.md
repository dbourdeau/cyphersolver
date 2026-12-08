# Notes: Wellcome MS Arabic 449, f. 1a (`qusuny1700`, Catalogue No. 2892)

## Manuscript & Provenance
- **Repository:** London, Wellcome Collection, `MS Arabic 449` (`WMS Arabic 449`), f. 1a (IIIF manifest `b20297191`, image `0002`, left-hand page).
- **Treatise:** Badr al-Din al-Qusuni (fl. 16th c.), *Kitab al-Durrah al-muntakhabah fi ma sahha min al-adwiyah al-mujarrabah* (17th-century manuscript; Haddad/Biesterfeldt no. 84).
- **Full-Codex Sweep:** All `63` canvases (`0001` to `0063`) were inspected. No alphabet key table (*miftah*) and no sibling encrypted folios exist elsewhere in the volume; marginalia on `f. 48b` (`0050`) are a standard 4x4 numerical magic square (*wafq*) for smallpox.

## Cipher System (Unified Zero-Parameter Eastern *Abjad*)
Both the upper 10-line alchemical block (`U_L01` to `U_L10`, `97/98` tokens) and the lower embedded plaster ingredients (`L_ING1` `4/7`, `L_ING2` `6/6`) use standard **Eastern *Abjad* (*hisab al-jummal*)** with zero free parameters:
1. **Units (`1` to `9`):** Bare Eastern Arabic-Indic digits (`1=alif` through `9=ta'`), with a crossed oval (`theta`) as an allograph for `ha (5)`.
2. **Tens (`10` to `90`) and Hundreds (`100` to `900`):** Written in three equivalent allographic forms:
   - LTR decimal zeros (`0`) to the right of the digit inside the RTL line (`09 = 90 = sad`, `001 = 100 = qaf`),
   - One or two supralinear dots above the digit (`1 dot = x10`, `2 dots = x100`: `4. = 40 = mim`, `2.. = 200 = ra`, `4.. = 400 = ta`), OR
   - One or two ligatured bottom loops (`_o = x10`, `_oo = x100`: `9_o = 90 = sad`, `3_o = 30 = lam`, `theta_o = 50 = nun`, `1_o = 10 = ya`, `4_o = 40 = mim`, `2_oo = 200 = ra`).

## Decipherment & Validation
- **Upper Block (`97/98` tokens):** An alchemical silver-mercury amalgamation recipe (`صيفت [?رزيقم] وهو ان تاخذ [?] [?كوزوت] درم ونشادر درهم وسليماني درهم وقمر درهم وحد عبد درهم وتلقم العبد بالقمر وتسحقهم جميعا`).
- **Lower Embedded Ingredients (`10/13` tokens):** Inside the clear urinary-retention plaster recipe (`صيفت لزقه الي حبس البول`), `L_ING2` decodes deterministically (`6/6`) to **`حصلبان`** (*hasalban*, rosemary, 3 dirhams); `L_ING1` decodes (`4/7`) to `?مر?ي?ه` (10 dirhams).
- **Statistical Proof (`M_total = 36` historical/loop hypotheses tested):** Against `9,999` random symbol-permutation controls on all `107` decoded tokens, `0/9,999` beat the real reading on `ar-mamluk` order-4 LM (`-3.141` vs `-4.795`, `z = 4.17`, `p_bonf = 0.0036`) and `0/9,999` beat it on external Arabic lexicon coverage (`0.850` vs `0.398`, `z = 4.78`, `p_bonf = 0.0036`). Standalone `docs/_validate.py` (`# model: ar-mamluk`, order 4) returns `underdetermined` for a free 33-parameter annealer (`--control` also returns `underdetermined`).

## Remaining gaps
- `U_L03` pos 10 (`1` smudged ink blot `?`) and `L_ING1` glyphs `g1, g4, g6` (`3` low-contrast looped top strokes in `?مر?ي?ه`) (`blocker: illegible`): `4` of `111` full-page tokens cannot be read reliably from the native `6640 x 4586 px` scan.
- `U_L01` (`نت`), `U_L02` (`رزيقم`), and `U_L03` to `U_L04` (`كوزوت`) (`blocker: no-key-material`): mechanically decoded by the zero-parameter Eastern *Abjad* rule, but lack attested lexical parallels in the checked classical Arabic corpora.

## Escalation
- [x] siblings: swept all `63` canvases of Wellcome IIIF `b20297191` (`13` native full-res scans + `50` contact-sheet openings); zero sibling cipher folios and zero *miftah* found.
- [x] clear-pages: inspected all clear text on `f. 1a` (treatise title, botanical gloss, two clear recipes) and same-hand marginalia on `ff. 2b, 21b, 22a, 48b`; none is a decipherment.
- [x] known-keys: pre-registered and tested `M_total = 36` historical Arabic *abjad*, *aiqab*, *aqlam*, and loop-numeral systems; standard Eastern *Abjad* broke both blocks with zero free parameters.
- [x] print: checked Fihrist TEI (`WMS_Arabic_449.xml`), Wellcome API (`bdd7p9r7`), Wikimedia `L0033664`, DECODE, Cryptiana, and scholarly catalogues; no published decipherment found.
- [x] key-rebuild: n/a (standard Eastern *Abjad* has zero free parameters; all `33` active allographs are fixed deterministically).
- [x] retry: re-inspected all upper blemishes and all `13` lower looped glyphs on 10x and 20x native crops, recovering interlinear `6..^ = خ` on `U_L03`, eliminating the phantom `7` on `U_L07` (`وحد`), and decoding `L_ING2 = حصلبان` (`6/6`) and `L_ING1` (`4/7`).

## Transcription doubts
- `U_L03` pos 8 (`6..^`): tiny interlinear superscript `6` above `1`; read: `خ` (`تاخذ`); checked: image, decode, transcription (`U_L03_taakhudh_10x.jpg`).
- `U_L03` pos 10 (`?`): heavy ink blot; read: `?` (unread); checked: image, decode, transcription (10x/20x crops and dual-pass `Pass A` vs `Pass B`).
- `U_L03` pos 11 (`2.`): `1` ink dot above `2` (mark to the left is a paper pinhole); read: `ك`; checked: image, decode, transcription (`U_L03_pos10_12_20x.jpg`).
- `U_L04` pos 4 to 9 (`4 002 04`): solid baseline dot `0` before `4`; read: `درم` (vernacular `درهم`); checked: image, decode, transcription (`U_L04_dirham_10x.jpg`).
- `U_L07` pos 6 (`8`): single N-shaped `8` matching `L_ING2` pos 1; read: `ح` (`وحد`); checked: image, decode, transcription (`U_L07_vs_L_ING2_ha_20x.jpg`).
- `L_ING1` glyphs `g1, g4, g6` (`?`): low-contrast/faint top strokes above bottom loops; read: `?` (unread); checked: image, decode, transcription (`L_ING1_7glyphs_20x.jpg`).
