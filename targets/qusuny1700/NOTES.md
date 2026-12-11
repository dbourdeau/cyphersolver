# Notes: Wellcome MS Arabic 449, f. 1a (`qusuny1700`, Catalogue No. 2892)

Finished (maintainer review, 8 Dec 2026, round 24): read in part, 20 of 25 cipher words (0.80), read after matching with key from external sources (the standard abjad). The blot and the faint signs are illegible; نت, رزيقم and كوزوت are decoded letters whose words stay unidentified after the Decknamen and lexicon search of PR #1513 (open-codes). Written up as `docs/qusuny1700.html`.

Contributed by impossiblebearclaw (PR #1495, 8 Dec 2026): transcription, decode, translation and validation.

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
- `U_L01` (`نت`), `U_L02` (`رزيقم`), and `U_L03` to `U_L04` (`كوزوت`) - blocker: open-codes; lexical, not a key problem: every letter's abjad value is certain but the words are not identified (cover name, dialect spelling or a sign misread are all open; a post-#1505 25x check ruled out plain LTR `450` and confirmed `5. 4..` = `نت`, plausible scribal siglum such as *nuqilat* `نقلت`, and OpenITI/Arabic/Persian/Ottoman lexical checks returned `0` confirmed matches, keeping all three open at `20/25 = 0.80`). Left: a specialist reader of Arabic alchemical cover names and the printed lexica not online; the online lexica, OpenITI and the sign check are done. Reclassed from no-key-material in the round-23 review; closed as open-codes in the round-24 review.

## Escalation
- [x] siblings: swept all `63` canvases of Wellcome IIIF `b20297191` (`13` native full-res scans + `50` contact-sheet openings); zero sibling cipher folios and zero *miftah* found.
- [x] clear-pages: inspected all clear text on `f. 1a` (treatise title, botanical gloss, two clear recipes) and same-hand marginalia on `ff. 2b, 21b, 22a, 48b`; none is a decipherment.
- [x] known-keys: pre-registered and tested `M_total = 36` historical Arabic *abjad*, *aiqab*, *aqlam*, and loop-numeral systems; standard Eastern *Abjad* broke both blocks with zero free parameters.
- [x] print: checked Fihrist TEI (`WMS_Arabic_449.xml`, `WMS_Arabic_450.xml`), Wellcome API (`bdd7p9r7`), Wikimedia `L0033664`, DECODE, Cryptiana, and Serikoff (Brill 2005): print not opened (not open access); the contributor's citation of its Appendix 3 no. 50 is not in the Fihrist record and was not checked. No published decipherment found.
- [x] key-rebuild: n/a (standard Eastern *Abjad* has zero free parameters; all `33` active allographs are fixed deterministically).
- [x] retry: re-inspected all upper blemishes and all `13` lower looped glyphs on 10x and 20x native crops, recovering interlinear `6..^ = خ` on `U_L03`, eliminating the phantom `7` on `U_L07` (`وحد`), and decoding `L_ING2 = حصلبان` (`6/6`) and `L_ING1` (`4/7`); post-#1505 25x check of `U_L01` (`U_L01_450_vs_nt_25x.jpg`) ruled out plain LTR `450`, and OpenITI / *Decknamen* / loanword sweep returned `0` confirmed hits for `رزيقم`, `كوزوت`, and all 28 `[*]كوزوت` prefixes.

## Transcription doubts
- `U_L01` (`5. 4..`): two supralinear ticks above-left of `4` and one elevated upper-right shoulder dot on `5` (matching `U_L06` `5. = ن` and `U_L02` `4.. = ت`, unlike baseline `0` in lower `١٠`); read: `نت` (plain LTR `450` ruled out); checked: image, decode, transcription (`U_L01_450_vs_nt_25x.jpg`).
- `U_L03` pos 8 (`6..^`): tiny interlinear superscript `6` above `1`; read: `خ` (`تاخذ`); checked: image, decode, transcription (`U_L03_taakhudh_10x.jpg`).
- `U_L03` pos 10 (`?`): heavy ink blot; read: `?` (unread); checked: image, decode, transcription (10x/20x crops and dual-pass `Pass A` vs `Pass B`).
- `U_L03` pos 11 (`2.`): `1` ink dot above `2` (mark to the left is a paper pinhole); read: `ك`; checked: image, decode, transcription (`U_L03_pos10_12_20x.jpg`).
- `U_L04` pos 4 to 9 (`4 002 04`): solid baseline dot `0` before `4`; read: `درم` (vernacular `درهم`); checked: image, decode, transcription (`U_L04_dirham_10x.jpg`).
- `U_L04` end / `U_L05` start (`1` | `1`): the alif of نشادر is written at the end of line 4 and again at the start of line 5 (decode نشا|ادر); read: نشادر, the repetition at the line break not counted as a word or a hole; checked: image (round-24 region crop: line 4 ends ٥. ٣.. ١, ن ش ا, with the alif clear, but the alif opening line 5 is not clear enough on the crop to confirm, so the mark stays), decode, transcription (both passes give the two alifs)
- `U_L07` pos 6 (`8`): single N-shaped `8` matching `L_ING2` pos 1; read: `ح` (`وحد`); checked: image, decode, transcription (`U_L07_vs_L_ING2_ha_20x.jpg`).
- `L_ING1` glyphs `g1, g4, g6` (`?`): low-contrast/faint top strokes above bottom loops; read: `?` (unread); checked: image, decode, transcription (`L_ING1_7glyphs_20x.jpg`).

## Maintainer review (8 Dec 2026, round 23)
- Checked f. 1a on the Wellcome IIIF image: the upper block is a column of Eastern Arabic-Indic numerals in which tens and hundreds carry one or two zeros (Arabic zero is a dot), so the dots are the zeros of the abjad value; the decode reads as an Arabic recipe (درهم repeated, وتلقم العبد بالقمر وتسحقهم جميعا). The second lower run حصلبان is the attested ḥaṣā lubān (rosemary).
- Method: the standard abjad table is a public key not tied to this page and was applied unchanged, so the method is *read after matching with key from external sources*, not key recovered from ciphertext-only; the `key recovered` contribution was dropped. The 33-parameter `_validate.py` run is moot for a fixed table (no parameter was fitted).
- Extent: the read bar counts words, 20 of 25 cipher words (0.80, read in part); the token figure (107 of 111, 0.964) is a sign count and does not decide the class.
- Not finished: the blot and the three faint signs in the first lower run are blocked (illegible), but نت, رزيقم and كوزوت are decoded letters whose words are unidentified; that is workable, so the target stays in progress. If a specialist or lexicon search finds no identification, they can be closed as unidentified words and the target written up as read in part.
- Prior art: Serikoff's printed catalogue (Brill 2005) is still not opened; the Fihrist/WAMCP record says only "recipes and a cryptogram".

## Post-#1505 Philological & Paleographic Follow-Up (Stage 09)
- **25x check of `U_L01` (`5. 4..` = `نت` vs `450`):** Side-by-side 25x inspection (`U_L01_450_vs_nt_25x.jpg`) rules out plain LTR `450`. `U_L01` shows two supralinear ticks above-left of `٤` (matching `4.. = ت` on `U_L02`) and one elevated dot at the upper-right shoulder of `٥` (matching `5. = ن` on `U_L06 pos 1`), unlike the baseline zero `٠` in the clear lower numeral `١٠`. Chronologically, `WMS Arabic 449` and `450` are post-1986 Wellcome shelfmarks (the Fihrist record dates `WMS Arabic 449` to the 17th c.; the contributor's Serikoff Appendix 3 no. 50 citation is not checked). `5. 4..` = `نت` is a plausible two-letter scribal siglum such as *nuqilat* (`نقلت`) and stays open.
- **Flyleaf context:** Directly below `U_L10`, the same hand wrote a clear 4-line *tinat al-hikmah* luting-clay recipe (`صيفت طينه وهو تبال حديد... وشعر وتراب... يعجنون بزلال البيض`), confirming the practical alchemical context of the upper recipe. At top right, a separate marginal gloss records a French botanical name for valerian (`حشيشة الهر اسمها بالفرنساوي بلورينه`).
- ***Decknamen* & loanword sweep:** Tested `رزيقم` and `كوزوت` plus all 28 `[*]كوزوت` single-letter prefixes across OpenITI Mamluk/classical texts (~4.6 MB) and Arabic/Persian/Ottoman lexical checks (Siggel, Dozy, Kas, Steingass, Redhouse / Ottoman *goz otu*) with `0` confirmed matches, keeping all three words open (`20/25 = 0.80`).

## Maintainer review (8 Dec 2026, PR #1513, round 24)
- **U_L01 checked on the image.** A region crop of the Wellcome IIIF scan shows the two dots above-left of ٤ and the dot at the upper right of ٥, so the line is the cipher pair 5. 4.. = نت and not a plainly written ٤٥٠. Whether نت stands for the abjad number 450 (a coincidence with the modern shelfmark WMS Arabic 450, which cannot be in the ink) or abbreviates a word stays open.
- **Serikoff.** The Fihrist TEI record gives the 17th-century date and Haddad/Biesterfeldt no. 84 but no Serikoff entry; the "Appendix 3 no. 50" citation is the contributor's and the print was not seen. The prior-art question rests on the Fihrist/WAMCP description ("recipes and a cryptogram").
- **Lexical sweep.** OpenITI and the lexica were searched by the contributor and not re-run here; nothing was found for رزيقم, كوزوت or [*]كوزوت. No solution step had been recorded for this work; added.
- **Outcome:** with the round-23 next steps done (Decknamen and lexica, line 1, Serikoff as far as available), the three words are closed as unidentified (open-codes), the blot and the faint signs stay illegible, and the target is finished as read in part: 20 of 25 cipher words (0.80), read after matching with key from external sources. Written up as `docs/qusuny1700.html`; the claims review of the new page is owed.
