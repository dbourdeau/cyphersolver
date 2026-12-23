# Worklog · conklin1925 (catalogue 850)

## 2026-12-22

1. **Catalogue and source retrieval:**
   - Checked `catalogue.json` entry #850 and confirmed no existing folder in `targets/` on `upstream/main` covers Conklin 1925.
   - Downloaded Klaus Schmeh's Cipherbrain post (25 Mar 2018) and all four image files locally outside git (`Declaration-of-Independence-encrypted.jpg` 1010×1500, `Declaration-of-Independence-encrypted-Footer.jpg` 2731×277, `Declaration-of-Independence-encrypted-bar.jpg` 590×390, and reference Stone engraving `Declaration-of-Independence.jpg` 1500×1775). Extracted the full post and all 15 comments.

2. **High-resolution footer transcription and bibliographic search:**
   - Split the 2731×277 footer image into three overlapping tiles and enlarged the numerical figures. Read the complete three-line footer verbatim: `DECLARATION OF INDEPENDENCE / 1339 words with the names of its 56 signers / (capitalization and punctuation indicated) keyed / with a study in high finance, a story of love and devotion, a history of successful effort ([3/8]000 words in all) in 1636 C.C. characters. / COPYRIGHT 1925 / William H. Conklin, M.D.`
   - Web and bibliographic searches located Joseph S. Galland, *An Historical and Analytical Bibliography of the Literature of Cryptology* (1945), identifying the author as **Dr. William Homer Conklin, M.D.** of **Ansonia, Connecticut** (M.D. 1882; practiced 1883–1935) and documenting both the 1925 broadsheet and his companion booklet *The code-word, the true cipher and the cryptogram* (Ansonia, Conn., [1925], held in the LoC George Fabyan Collection alongside Xerox/letter material in the NCM Lou Kruh Collection).
   - Confirmed the system is a 1925 invented geometric cipher script ("A True Cipher"), not shorthand.

3. **Grid geometry and exact character count:**
   - Measured row-by-row stem counts across all 40 grid rows and verified visually on enlarged Row 1, Row 39, Column 1, and right-edge strips.
   - Corrected the transposed catalogue estimate ("about 39 columns × 41 rows"): the sheet holds **3 title lines (5 + 5 + 12 = 22 characters)**, **39 full rows × 41 columns = 1,599 characters**, and **13 characters on partial Row 40** = **1,634 characters** total (plus a separate 2-mark bottom-margin endorsement).
   - Localized `bar.jpg` inside the full sheet via FFT normalized cross-correlation (`r = 0.858`, scale 0.61, `x = 313, y = 527, w = 360, h = 238`), placing it at Rows 11–18, Columns 12–28 (inside the `"He has ..."` / `"For ..."` grievance section of the Declaration).

4. **Glyph anatomy and controlled repeat tests:**
   - Segmented all 128 unclipped interior glyphs in `bar.jpg` by connected components, centered on the vertical stem, and computed the stem-normalized vertical attachment profile. Found a 5.4× mid-left gap (`0.068` at bins 18–21 vs. `0.339` top-left and `0.367` bottom-left) partitioning the left side into Upper-Left and Lower-Left zones, while right-side attachments span upper, middle, and lower zones continuously (`0.426`, `0.243`, `0.334`).
   - Tested unkeyed word-for-word substitution against the official Stone engraving Declaration of Independence (1,338/1,339 title+body words; 1,458 with 56 signers):
     - Full text has 11,938 identical word pairs (`of` ×79, `the` ×76, `to` ×64, `and` ×55); 0/1,331 contiguous 128-word windows have 0 repeats (min 33, median 105).
     - `bar.jpg` (128 high-res glyphs) has 0 exact duplicates (max stem-masked cosine `0.780`, 0 pairs ≥ `0.80`; visual check of top 10 pairs confirms 0 identical glyphs).
     - Full sheet (1,599 body glyphs) has only 2 stem-masked pairs ≥ `0.85` (max cluster degree 1 vs. 78 expected for `of`).
   - Visually transcribed all 56 unclipped high-resolution glyphs (22 title + 10 unclipped Row-39 footer `F02–F11` + 24 `bar.jpg` rows 1–2) into `transcription.txt` using explicit 4-quadrant feature notation (`UL.UR.LL.LR`). All 56 codes are distinct (`56/56`, `IC = 0.00000`, sum of marginal quadrant entropies `12.41` bits/glyph; 10,000-trial independent-quadrant permutation control gives `P(0 repeats) = 0.4875`).

5. **Validation and packaging:**
   - Wrote standalone `analyze_conklin.py` (stdlib-only on `transcription.txt`, plus optional `--images` flag for full scan verification), `NOTES.md`, `WORKLOG.md`, and `profile.json`.
   - Ran `analyze_conklin.py`, `docs/_check_profile.py conklin1925`, `docs/_check_reading.py conklin1925`, `docs/_check_terms.py conklin1925`, and `docs/_texts.py` checks.
