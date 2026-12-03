# Settling brief: Nucci figure-cipher pages (28 Nov 2026)

You are helper C, the settler. Helpers A and B transcribed four figure-cipher pages blind and independently. Your job: one settled transcription per page, by looking at the image wherever they disagree. You are not told what the pages say and must not decipher, group into pairs or guess meaning. No web, no downloads, no helper agents.

Images in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`: ua982_c1150R.jpg (page 394A_1150r), ua982_c1152R.jpg (394A_1152r), ua983_c130R.jpg (395_130r, first 10 figure lines only), ua1005_c625V.jpg (413_625v, the figure lines at the top only). Do NOT open any other image in that folder (several are decipherments).

Files in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci/`:
- `TRANSCRIBE_BRIEF_nucci.md` (the notation; use the same);
- `transcripts/A_<page>.txt`, `transcripts/B_<page>.txt` (glyph guides at the top);
- make yourself a disagreement list with `python3 -I ../scripts/diff_ab.py <page>` run from inside `nucci/` (it reads `transcripts/A_<page>.txt` and `B_`; noisy where bracket notation differs).
- Cropping: `zsh ../scripts/crop.sh SRC OUT x0 y0 x1 y1` then `sips --resampleWidth 1400 OUT --out OUT`; crops go in `nucci/helper_C_crops/`.

Step 1, glyph labels. Check A's and B's glyph guides against the images and the clear date "1549" on 1150r and 1152r. Fix one label per written shape. Known hard cases they both reported: 3 against 7 (belly or not), 5 against 8 (open S-shaped 8), 0 against 9 (tail), 2 against 7, the u-shaped sign (15 or 11?), and whether the stroke after a 4 is a separate dash. Decide the dash question once, by a rule you state, and apply it the same way everywhere (write `-` when it is a separate mark). Both helpers report extra doubled figures ("77", "33") where zooming showed one figure fewer: check every doubled figure at zoom.

Step 2, settle. Line by line. Where A and B agree, keep it unless the image plainly shows otherwise. Where they disagree, look and decide. Keep `[x/y]` only where you still cannot decide after looking. Line counts: both found 22 figure lines on 1150r, 27 on 1152r, 10 taken on 130r, 8 on 625v.

Output: `nucci/transcripts/S_<page>.txt` for all four pages, same format (`L01:` ...), with the glyph guide on top, in the order 394A_1150r, 394A_1152r, 395_130r, 413_625v (save each as you finish). At the end of each: a `COUNT:` line with the number of disagreements settled for A, for B, for neither, and still open. Report back in under 200 words.
