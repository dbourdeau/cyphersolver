# Protocol: one held-out measure of the `anover1610` key on BNE Mss/8695 no. 13, and a rule for closing codes

Written 2026-12-23 16:21 UTC.

**State of knowledge.** No. 13 is a letter of Philip III to the Count of Fuentes, December 1609 (PDF 871 right, 872 left). Its author has seen the first eight cipher lines at full size, to recognise the cipher, and all pages of the volume's remaining letters as 300-pixel thumbnails on which nothing can be read. The clear leaf (PDF 873 right, 874 left) has not been opened. No score of any kind has been computed on this letter. The first lines of the cipher of nos. 14, 11 and of three letters of Juan Vivas (V1-V3) were seen too; no. 14 opens with the group 114 and the heading of V2 is "101 33" or "101 55".

**1. The test.**
- **Key**: `key.tsv` = `targets/anover1610/key.tsv` at origin/main 4b896345050, unchanged, with its rows 36, 42 and 77 although the folder already says they look wrong.
- **Cipher**: copied twice, by the author and by a separate AI agent that has no key and sees no clear leaf. Differences are settled on the image only. The result is `copies/N13_cipher.txt`, hashed before the clear leaf is opened, never corrected afterwards. Marks: `~` loop or T above, `_` underlined (both nulls, as in the folder's README, left out); `+` two dots or cross above, `^` caron above, `#` double cross above. A marked group with no row of its own has no value. `?` = not read, left out.
- **Clear**: copied in full by two separate agents that see neither cipher, key nor each other; differences settled on the image by a third reader who has not seen the score. Struck words out, interlinear words in, abbreviations expanded, unread places [...]. Words that stand in clear in the letter itself are left out. `copies/N13_clear.txt`, hashed before the score.
- **Measure, once**: `score.py`. PASS if in place >= 0.90, coverage >= 0.85, similarity >= 0.70, and in-place share and similarity each at least 0.20 above the best of 200 shuffled keys. Otherwise FAIL. (Bars: the two earlier letters of this folder gave 0.973 in place; the key lacks many word codes, hence the lower similarity bar, which is above that of `vivas1603`, 0.60.)

**2. Closing codes** (nos. 13, 14, 11, V1-V3, after the test). A code is CLOSED (grade C) only if a) the sign is legible, b) both immediate neighbours have a grade C value, or a word in clear, in place, c) what is left of the clear between them is exactly one value, d) no other occurrence in these letters contradicts it. Otherwise "probable", not added as C. Aimed at first: the open codes of I 242,29 (U01, 101, 114, 241, e, fo, 28~, 58~).

**3. Counts.** The strict word count of I 242,29 (77 of 89) moves only for a word whose every group then has a grade C value or is a mark shown to be null elsewhere in the series by rule 2.
