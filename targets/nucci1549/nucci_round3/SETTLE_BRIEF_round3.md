# Settling brief, Nucci round 3 (28 Nov 2026)

You are helper C, the settler. Helpers A and B transcribed six figure-cipher pages blind and independently. Your job: one settled transcription per page, by looking at the image wherever they disagree. You must not decipher, group into pairs or guess meaning. No web, no downloads, no helper agents.

Images in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`. Open ONLY: ua983_c130R.jpg (page 395_130r_rest, figure lines 11 to end), ua983_c130V.jpg (395_130v, figure lines at top), ua1005_c626R.jpg (413_626r), ua1005_c626V.jpg (413_626v, figure lines at top), ua1005_c627R.jpg (413_627r), ua1005_c627V.jpg (413_627v, figure lines at top). Do NOT open any other image in that folder (several are decipherments, e.g. ua983_c131*, ua1005_c628*).

Work folder: `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round3/`.
- notation: `TRANSCRIBE_BRIEF_round3.md` (use the same);
- inputs: `transcripts/A_<page>.txt`, `transcripts/B_<page>.txt`;
- glyph labels: the guide at the top of `../nucci/transcripts/S_394A_1150r.txt` (lines 1-20) is the settled standard from the earlier round; keep it, including the DASH RULE;
- disagreement list: from inside `nucci_round3/`, `python3 -I scripts/diff_ab.py <page>`;
- cropping: `zsh ../scripts/crop.sh SRC OUT x0 y0 x1 y1` then `sips --resampleWidth 1400 OUT --out OUT`; crops go in `helper_C_crops/`.

Line numbering: A and B may differ by a line on 626v (A 11, B 12 lines). Settle the line count first on the image. On 130r_rest keep numbers L11 onward. Keep the line breaks of the manuscript.

Priorities: the dots and ticks ABOVE figures (`^`) matter most; check every one either helper marks. Then 2/7, 3/7, 5/8, the u-shaped sign (15), doubled figures (zoom: often one figure fewer). Keep `[x/y]` only where you still cannot decide after looking. 627r lines 3-9 are smeared: do your best, mark `?` where nothing can be read.

Order (save each file as you finish it): 395_130r_rest, 395_130v, 413_626r, 413_626v, 413_627r, 413_627v. Output `transcripts/S_<page>.txt`, glyph notes on top, one `L..:` line per manuscript line, and at the end a `COUNT:` line (disagreements settled for A, for B, for neither, still open).

Report back in under 200 words.
