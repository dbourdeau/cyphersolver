# Settling brief: Babbi figure-cipher pages (28 Nov 2026)

You are helper C, the settler. Two helpers (A and B) transcribed five figure-cipher pages blind and independently. Your job: produce one settled transcription per page by looking at the image wherever they disagree. Like them, you are not told what the pages say and must not try to decipher, group into pairs or guess meaning. Open only the five images and the files named here. No web, no downloads, no helper agents.

Images in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`: ua445_c368R.jpg (page 445_368), ua444_c127R.jpg (444_127), ua444_c113R.jpg (444_113, only the 4-5 lines of figures in the lower half; ignore the small words above them), ua445_c386R.jpg (445_386), ua991_c675R.jpg (402A_675). Do NOT open any other image in that folder.

Files in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/`:
- `helper_brief/TRANSCRIBE_BRIEF.md` (the notation; use the same);
- `transcripts/A_<page>.txt`, `transcripts/B_<page>.txt` (each with its glyph guide at the top);
- `transcripts/DIFF_<page>.txt`, a machine list of character-level disagreements (noisy: bracket notation shows up as false differences).
- Cropping: `zsh scripts/crop.sh SRC OUT x0 y0 x1 y1` then `sips --resampleWidth 1400 OUT --out OUT`; your crops go in `helper_C_crops/`.

Step 1, glyph labels. A and B partly use different digit labels for the same written shapes (for example A calls a y-shaped figure with a long left-curving tail "7", B calls it "4"; A's looped crossed "4" is B's "[4/8]"; A's and B's 7/9/1 differ in places). From the images (the carta numbers and the date "28 di Marzo 1555" on 444_113, and any other figures you can see on these five images), settle what this writer's 0-9 are, and fix one label per written shape. If two shapes are distinct but you cannot tell which digit each is, give them distinct labels anyway and say so (for example call the second one `x`). Write this guide at the top of each settled file, with the A-label and B-label each shape corresponds to.

Step 2, settle. Go line by line. Where A and B agree (after relabelling), keep it unless the image plainly shows otherwise. Where they disagree, look and decide; dots below matter as much as figures, so settle dot presence and attachment too. Keep `[x/y]` only where you still cannot decide after looking.

Output: `transcripts/S_<page>.txt` for all five pages, same line format (`L01:` ...), in this order: 445_368, 444_127, 444_113, 445_386, 402A_675 (save each as you finish). At the end of each: `COUNT:` line, the number of disagreements you settled for A, for B, for neither, and the number still open. Also a file `transcripts/S_GLYPHS.md` with the glyph table. Report back in under 200 words.
