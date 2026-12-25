# S2-03a transcription notes v1.0, 22 Dec 2026 (written before any decode)

1. [measured] Six records are frozen here, in the brief's order: R8133, R8136, R8139, R8138, R8134, R8132 (9 images: 1 + 1 + 1 + 2 + 2 + 2). The other 11 records of the brief (R8128, R8124, R8123, R8122, R8120, R8118, R8117, R8116, R8115, R8114, R8113) are NOT transcribed in this batch.
2. [measured] Blindness: no key file (out/S2_01/K1_key, out/S2_02/K2_key_v1.1_proposal, work_s2/key) was opened and no decoder was run in this session before this freeze. The reader had read the S2-02 RESULT file (figures and structure, no key values), the S2-02 transcription notes, tok.py, and the first lines of the S2-02 transcription and one raw file (digits). So this is key-blind, not context-blind.
3. [measured] Lone digits that fit no structural rule (written "d!"): R8133 6, R8136 3, R8139 5, R8138 10, R8134 16, R8132 0; total 6 + 3 + 5 + 10 + 16 + 0 = 40. Each marks a likely miscount or misread. Left as seen.
4. [measured] Two-digit groups never seen in the S2-01 or S2-02 transcriptions (structure check only, no key): R8133 0 of 262; R8136 0 of 210; R8139 2 of 312 (both "00"); R8138 3 of 473 ("49" twice, "00" once); R8134 2 of 511 ("83" twice); R8132 0 of 304.
5. [derived] Runs of the same glyph are the main risk. One zoom on R8136 showed I had read three 3s where there are two. Runs of 7 (written like ">") were often counted as three; some are real (seen at high zoom in R8138 page 2 and R8132 page 2), some are probably two. Doubtful runs carry "?" where I noticed them.
6. [derived] R8139 and R8138 (1746 to 1747, a different clerk, addressed at the foot to Mons. Nunzio, Napoli) write a small "0" with a rising tick. I typed it as 0. The unseen group "00" in both letters suggests some of these are another digit (6 or 8). Not changed.
7. [derived] R8138 is tiny and dense (about 60 digits a line). Page 1 was read from half-width bands at the limit of legibility; page 2 from thirds, which is much clearer. Page 1 will carry more errors. One interlinear correction (line 18) and three struck passages are marked.
8. [derived] R8134 is heavily blotted with ink halo on both pages; blotted digits are "x" (a group holding x is "?"). Two struck passages on page 1 (lines 19 and 20) and one large blot (line 18) may hide text.
9. [derived] R8133 line 8: the first of three 7-like marks after "lascierà" may be a comma. Left as a digit.
10. Extra or missing terminators (digit 2) do not change the unit count: the tokeniser treats every 2 as a terminator and resyncs there, so a miscounted digit damages one word only.
11. Clear-text words inside braces were read quickly for context and are not checked letter by letter. Dates and folios as read from the page heads: R8133 Roma 22 Aprile 1746, f.211; R8136 Roma 3 Giugno 1746, f.248 (number unclear); R8139 Roma 9 Giugno 1747, f.260; R8138 Roma 12 (day unclear) Dec. 1746, f.236; R8134 Roma 29 Aprile 1746, f.213; R8132 Roma 16 Aprile 1746, f.209.
12. A blind second reader is still owed for each letter.

AI-checked; no person has checked this by hand.
