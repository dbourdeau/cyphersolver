# W. H. Conklin's 'C.C. characters' cryptogram of the Declaration of Independence (1925) · catalogue 850

Status: attempted, open (`not read`).

**No key recovered and no decipherment obtained.** The broadsheet is confirmed to be a genuine 1925 invented-script cipher (not shorthand) by Dr. William Homer Conklin, M.D., of Ansonia, Connecticut. Reading the high-resolution footer verbatim and checking Joseph S. Galland's 1945 bibliography explains why the ciphertext resists direct alignment with the Declaration of Independence: Conklin explicitly states that the 1,339-word Declaration and its 56 signers are *keyed* with three additional unpublished texts ("a study in high finance, a story of love and devotion, a history of successful effort") totaling 3,000 or 8,000 words in all, and rendered in 1,636 compound "C.C." (Conklin Cryptogram) characters. Quantitative repeat tests across 56 transcribed high-resolution glyphs, all 128 interior glyphs of the high-resolution close-up, and all 1,599 body glyphs falsify an unkeyed word-for-word substitution.

## Document and sources

- **Repository and shelfmark:** New York Public Library, Manuscripts and Archives Division, MssCol 176 (Bacon cipher collection, Riverbank Labs boxes 13–21; exact box not cited in the online post).
- **Online photographs inspected:** Klaus Schmeh, [Cipherbrain, 25 Mar 2018](https://scienceblogs.de/klausis-krypto-kolumne/2018/03/25/an-encrypted-message-from-1925/):
  - Full sheet: `Declaration-of-Independence-encrypted.jpg` (1010 × 1500 px).
  - High-resolution footer and bottom grid row: `Declaration-of-Independence-encrypted-Footer.jpg` (2731 × 277 px).
  - High-resolution body close-up: `Declaration-of-Independence-encrypted-bar.jpg` (590 × 390 px).
- **Prior art check:** Checked Cipherbrain (post and all 15 comments), DECODE (no record), Cryptiana (no entry), and web/Archive.org bibliographies. Cipherbrain commenter Thomas (comments #7 and #10, 26 Mar 2018) identified the signature as Dr. William H. Conklin and pointed to two offline archival holdings:
  - National Cryptologic Museum (Fort Meade), Lou Kruh Collection: *"Conklin, Dr. W.H. The Conklin Cryptogram. A True Cipher. Two Xerox pages plus Conklin letter and other material."*
  - Library of Congress, George Fabyan Collection: W. H. Conklin, *"The code word"* (full title recorded in Galland 1945 below).
- **No key, legend, or decipherment appears on the NYPL sheet.** No online scan of Conklin's companion booklet or letter was found.

## Verbatim footer and bibliographic identification

Previous summaries omitted the fine print along the bottom of the 2731 × 277 px footer photograph. Reading that photograph directly gives three lines of hand-lettered English to the right of the final partial row:

> `DECLARATION OF INDEPENDENCE` | `1339 words with the names of its 56 signers` | `COPYRIGHT 1925`
> `(capitalization and punctuation indicated) keyed` | `William H. Conklin, M.D.`
> `with a study in high finance, a story of love and devotion, a history of successful effort ([3/8]000 words in all) in 1636 C.C. characters.`

Two bibliographic records independently confirm the author, place, and companion treatise:

1. **Joseph S. Galland**, *An Historical and Analytical Bibliography of the Literature of Cryptology* (Northwestern University, 1945), catalogs two 1925 publications by **William Homer Conklin** of **Ansonia, Connecticut**:
   - *A cryptogram—8000 words in 1636 characters: Declaration of Independence, keyed with a study in high finance, a story of love and devotion and a history of successful effort . . .* (Ansonia, Conn., 1925).
   - *The code-word, the true cipher and the cryptogram* (Ansonia, Conn., n.d. [1925]).
2. Local historical records for Ansonia and Derby, Connecticut, identify **Dr. William H. Conklin, M.D.** (born in Fairfield, CT; M.D. 1882; practiced medicine on North Main Street in Ansonia from 1883 until his death in 1935).

**Scope verification (shorthand check):** Catalogue entry #850 requested checking whether the signs are a shorthand system. They are not shorthand. Shorthand systems use cursive, variable-length phonetic strokes for writing speed; Conklin's C.C. characters are rigid, uniform-height vertical-stem geometric glyphs arranged in a regular rectangular grid, explicitly titled by their inventor *"The Conklin Cryptogram. A True Cipher."* and *"keyed"* with three additional texts. The target belongs in scope as a 1925 invented-script cipher.

## Grid geometry and character count

Catalogue entry #850 described the sheet as "about 39 columns × 41 rows". Direct stem-by-stem row and column tracking on the 1010 × 1500 full-sheet photograph (verified visually on enlarged Row 1, Row 39, Column 1, and right-edge strips, and reproduced by `analyze_conklin.py --images`) shows the dimensions are transposed:

- **Three centered title lines:** 5 large characters (Line 1) + 5 small characters (Line 2) + 12 medium characters (Line 3) = **22 characters**.
- **Main rectangular grid (Rows 1–39):** exactly **41 columns** on every single one of the 39 full rows (41 × 39 = **1,599 characters**).
- **Partial Row 40 (left of the footer):** **13 characters**.
- **Total in title and grid:** 22 + 1,599 + 13 = **1,634 characters**.
- **Bottom-margin endorsement:** centered below `DECLARATION OF INDEPENDENCE` sits a separate 2-mark ink endorsement (one C.C.-style stemmed mark followed by a letter/numeral resembling `A` or `4`). Counting or excluding this mark (or a 2-sign counting slip where the `3` in `1636` was overwritten by hand) accounts for the difference between 1,634 grid+title glyphs and the printed figure `1636`.

Fast Fourier normalized cross-correlation places the high-resolution body close-up `Declaration-of-Independence-encrypted-bar.jpg` (590 × 390 px, scale factor 0.61) inside the full sheet at `(x = 313, y = 527, w = 360, h = 238)`, `r = 0.858`, spanning approximately **Rows 11–18, Columns 12–28**. On a standard linear traversal of the Declaration of Independence, rows 11–18 (~28%–47% through the text) sit inside the repeated `"He has ..."` and `"For ..."` grievance clauses.

## Glyph architecture and quadrant analysis

Every C.C. character consists of a straight vertical central stem with angular strokes (horizontal bars, ~45° upward or downward diagonals, doubled parallel ticks, closed triangles or flags, chevrons, and rare detached marks such as `R39.C19`) attached to its left and right sides.

Connected-component segmentation of all **128 unclipped interior glyphs** in `bar.jpg` (median stem height 38.0 px, IQR 35.8–41.0 px; median width 18.0 px), normalized vertically from stem top (0) to stem bottom (39), reveals a marked left–right asymmetry:

- **Left side of stem:** stroke attachment density drops sharply at the stem midpoint (bins 18–21: mean `0.068`), compared to `0.339` at top-left (bins 02–05) and `0.367` at bottom-left (bins 34–37) — a **5.4× mid-left gap** cleanly dividing the left side into **Upper-Left (UL)** and **Lower-Left (LL)** zones.
- **Right side of stem:** stroke density remains active across upper (`0.426`), middle (`0.243`), and lower (`0.334`) zones, with 128/128 glyphs carrying right-side strokes and 126/128 carrying left-side strokes.
- **Not standard Cistercian numerals:** although visually reminiscent of medieval Cistercian ("monks'") numerals, the inventory exceeds the 9-value Cistercian quadrant grammar (triple right strokes, doubled parallel ticks, middle-right attachments, chevrons, and detached marks occur).

In `transcription.txt`, all **56 unclipped high-resolution glyphs** from the three clearest regions (all 22 title glyphs, all 10 unclipped Row-39 glyphs in `Footer.jpg`, and the first 24 interior glyphs of `bar.jpg`) are encoded in an explicit 4-quadrant feature notation (`UL.UR.LL.LR`). Running `python analyze_conklin.py` measures:

- **56 / 56 distinct full feature codes** (0 repeats, `IC = 0.00000`, unchanged when all `?` doubt flags are stripped).
- **Quadrant marginal entropies (? stripped):** `UL` = 15 distinct shapes (`3.31` bits), `UR` = 13 shapes (`2.88` bits), `LL` = 12 shapes (`2.92` bits), `LR` = 19 shapes (`3.30` bits); sum of marginal entropies = **12.41 bits/glyph**.
- **Independent-quadrant permutation control (10,000 trials, N = 56):** shuffling the four quadrant columns independently gives a mean of `0.707` repeat pairs and `P(0 repeats) = 0.4875`, matching the observed `0` repeats.

## Controlled repeat tests against the Declaration of Independence

Commenters previously hypothesized a 1-glyph-per-word substitution because 1,636 characters is close to the Declaration's word count. `analyze_conklin.py` tests this against the official Stone engraving text of the Declaration of Independence (1,338 title+body words, or 1,339 splitting `self-evident`, matching Conklin's `1339 words`; 1,458 words with all 56 signers; 7,252 letters; 8,886 characters including spaces and punctuation):

| Model / Dataset | N | Distinct | Exact repeat pairs | Max cluster / freq | Windows with 0 repeats |
| --- | ---: | ---: | ---: | ---: | --- |
| Unkeyed word-for-word Declaration (full, case-sensitive) | 1,458 | 683 | 11,938 | 79 (`of`), 76 (`the`) | — |
| Unkeyed Declaration, contiguous 56-word windows | 56 | 35–51 | 6–57 (med 20) | 2–8 | 0 / 1,403 (0.0%) |
| Unkeyed Declaration, contiguous 128-word windows | 128 | 74–107 | 33–202 (med 105) | 4–12 | 0 / 1,331 (0.0%) |
| Unkeyed 5-character blocks (Declaration, all chars) | 1,777 | 1,500 | 519 | 12 (`' the '`) | — |
| Unkeyed 4-letter blocks (Declaration, A–Z) | 1,813 | 1,428 | 727 | 11 (`TION`) | — |
| **Observed: 56 transcribed HD glyphs (`transcription.txt`)** | **56** | **56** | **0** | **1** | **0 repeats** |
| **Observed: 128 HD interior glyphs (`bar.jpg`, stem-masked)** | **128** | **128** | **0 (cos >= 0.80)** | **max cos 0.780** | **0 duplicates** |
| **Observed: 1,599 body glyphs (full sheet, stem-masked)** | **1,599** | — | **2 (cos >= 0.85)** | **max degree 1** | **no 50–79× clusters** |

Even on Title Line 3 (`The unanimous Declaration of the thirteen united States of America,`, where `of` and `the` each occur twice), all 12 glyphs (`T3.01–T3.12`) are visually distinct. Visual inspection of the top 10 closest pairs in `bar.jpg` and top 8 closest pairs on the full sheet confirms zero identical glyph clusters of the size required by unkeyed word substitution.

This negative result agrees directly with Conklin's own footer statement: the Declaration of Independence is **keyed** with three unpublished texts (*a study in high finance, a story of love and devotion, a history of successful effort*), raising ciphertext entropy across the four quadrants and suppressing word-level repetition.

## Transcription doubts

- **Full-sheet resolution limit:** At 1010 × 1500 px, each body glyph occupies roughly 21 × 29 px, which blurs fine single vs. doubled ticks, small triangles, and detached marks (such as the floating element on `R39.C19` visible only in the 2731 × 277 footer photograph). Accordingly, only the 56 clearly legible, unclipped high-resolution glyphs are transcribed in `transcription.txt`; the remaining 1,578 body glyphs are left untranscribed pending a high-resolution scan of the NYPL sheet.
- **Clipped Row-39 glyphs in `Footer.jpg`:** Because the footer photograph tilts slightly upward toward the right, `F01` (col 14) is clipped on the left and `F12–F27` (cols 25–40) are clipped across their upper stems; only `F02–F11` (`R39.C15–R39.C24`) are unclipped and included in `transcription.txt`.
- **Small glyphs in Title Line 2:** `T2.01–T2.05` are drawn at roughly half the height of Title Line 1; doubtful fine strokes on `T2.01`, `T2.04`, `T2.05` (and on `T3.01`, `T3.04`, `T3.11`, `B01.08`, `B02.05`, `B02.08`) are explicitly marked `?` in `transcription.txt`. Stripping all `?` flags leaves all 56 codes distinct (`56/56`).
- **Ambiguous digit in the footer total:** In `([3/8]000 words in all)`, the handwritten leading digit is cramped against the opening parenthesis and can be read as `3` or `8`. Galland (1945) printed `8000` (Archive.org OCR occasionally rendered Galland's `8000` as `5000`); `3000` would match ~1,458 Declaration words paired with an equal-length ~1,540-word running key. The `3` in `1636` is also visibly overwritten by hand.
- **No human palaeographer check:** All visual transcriptions and image checks in this dossier were performed by an AI model (`Gemini Neon High`) under contributor supervision; no independent blind human check of the glyph shapes has been performed.

## Remaining gaps

- **0 / 1,634 characters deciphered.** The underlying glyph-to-symbol specification (what each quadrant stroke encodes and how capitalization and punctuation are represented) and the keying method combining the Declaration with Conklin's three unpublished texts (*a study in high finance, a story of love and devotion, a history of successful effort*) are absent from the NYPL broadsheet and remain unknown.
- **1,578 / 1,634 characters untranscribed** at fine stroke level due to the 1010 × 1500 px resolution of the full-sheet photograph.

## Escalation

1. **Library of Congress, George Fabyan Collection:** Consult or request digitization of W. H. Conklin, *The code-word, the true cipher and the cryptogram* (Ansonia, Conn., n.d. [1925]), cited by Galland (1945) and noted in Cipherbrain comment #10. This companion publication likely defines the C.C. character table and keying procedure.
2. **National Cryptologic Museum (Fort Meade), Lou Kruh Collection:** Consult *"Conklin, Dr. W.H. The Conklin Cryptogram. A True Cipher. Two Xerox pages plus Conklin letter and other material"* (Cipherbrain comment #7), specifically Conklin's accompanying letter, which may explain the construction or supply the three keyed texts.
3. **New York Public Library, Manuscripts and Archives Division, MssCol 176 (Bacon cipher collection, Riverbank Labs boxes 13–21):** Request a high-resolution (>= 400 dpi) archival scan of the full broadsheet (and verify the box/folder number and verso) once Conklin's glyph specification is recovered from the LoC or NCM holdings, so all 1,634 characters can be transcribed unambiguously.
