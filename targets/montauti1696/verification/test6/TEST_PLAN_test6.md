# Test 6 (held-out): a reader's division and reading, by the rules of the sixteen letters, on Codex 531 ff. 34r-35r
Written 22 Dec 2026 before any figure or interline of these pages was read.

**Why.** No held-out test has measured what the count of montauti1696 rests on: a reader's division and reading of run-on
figures under the fixed rules (independent check, LAST_LOOK.md).

**Letter.** Chosen with random.Random(20261222).choice from the dated, fully interlined letters of Codex 531 that nobody has
transcribed or used [items 6 (9r-9v), 8 (16r-17v), 15 (31r-33r), 16 (34r-35r) of c531/INVENTORY.tsv]. Excluded: item 3 (6r seen
by the builder), 10 (test 5), 14 (24v seen), 18 (partly interlined); 7 and 9 are undated sheets. Result: **item 16, Florence,
12 May 1696, ff. 34r, 34v, 35r**. Images: the 1600-px set on disk (sources/raw/montauti_penn/codex531/w1600).
Limit: the code search of 22 Dec recorded interline words over code numbers on these pages (c531/CODES.tsv); no one in this test
may open that file before the comparison.

**Procedure, in this order.**
1. The builder makes line crops of the three pages with the interline covered (white band over the space between figure
   lines); a helper who reads nothing else checks each crop: is any interlinear writing visible? Crops failing the check are
   redone until none shows writing between the lines.
2. Reader R (an AI helper who never sees the uncovered pages, the interline or c531/CODES.tsv) copies the figures twice from the
   masked crops, settles its own differences on the masked crops, then divides and reads the cipher by the rules of the sixteen
   letters (helper/BRIEF_READ.md: numbers of key_v5.json only; dots as the rules allow; no figure changed; † for letters that
   make no word; [ ] for letters the figures do not give). Output: c531/t6/reading.md. The builder hashes it at once
   (c531/t6/FROZEN_test6.txt).
3. Only then helper I copies the interline twice on its own from the uncovered pages and settles its differences on the image:
   c531/t6/interline.txt.
4. Score (scripts/heldout7.py, hashed in step 0): letters of the reader's cipher passages (all words, holes included as
   written: † words count with their letters, [x] letters are left out, [..] and codes without value give nothing) against
   the interline letters, both normalised (lower case, accents off, v=u, j=i, h dropped, double letters single, non-letters
   off). Score = matched interline letters / interline letters, edit-distance alignment.
5. Every miss is classed after the score: division, transcription of figures, clerk, key value, interline (writer or copy).

**Pass mark: 90%** of the interline letters, as in test 5. No second try with changed rules. A wrong key value that comes out
of it is corrected openly and the count of the sixteen letters rerun.
