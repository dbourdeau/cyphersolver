# Blind transcription brief, Nucci round 3 (28 Nov 2026)

You are a transcription helper (A or B, as you are told). Your only job: transcribe figure-cipher pages exactly as written, sign by sign. You are not told what they say, and you must not look for or use any decipherment. Nothing goes on the web; no downloads; no helper agents of your own. Do not open other helpers' files.

Images (2000 x 2829 px, Archivio di Stato di Firenze, Mediceo del Principato, read-only), in
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`.
Open ONLY the images in this table. Several other images in that folder are decipherments (in particular ua983_c131R/V, ua1005_c628R/V, ua982_c1151*, ua982_c1153*); opening them would spoil a test.

| page id | file | what to transcribe |
|---|---|---|
| 395_130r_rest | ua983_c130R.jpg | figure lines 11 to the end of the block (line 1 = first figure line under the address "Ill.mo et Ecc.mo S. Duca"); number your lines L11, L12, ... |
| 395_130v | ua983_c130V.jpg | the figure lines at the top (about 11); stop where the clear text begins |
| 413_625r | ua1005_c625R.jpg | only the figure line(s) at the very top (one or two); the clear text below is not wanted |
| 413_626r | ua1005_c626R.jpg | all figure lines (about 32, including the 2 short lines at the top) |
| 413_626v | ua1005_c626V.jpg | the figure lines at the top (about 11); ignore the mirror-image show-through below |
| 413_627r | ua1005_c627R.jpg | all figure lines (about 30) |
| 413_627v | ua1005_c627V.jpg | the figure lines at the top (about 8); ignore the show-through below |

Glyph forms: this is the same writer and the same figure system as pages already transcribed. Read the glyph guide at the top (lines 1-20 only) of `output/florence_ciphers_2026-11-28/nucci/transcripts/S_394A_1150r.txt` and use the same labels and the same DASH RULE; note any shape that does not fit it. Do not read the rest of that folder.

Cropping: `zsh "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/scripts/crop.sh" SRC OUT x0 y0 x1 y1` (pixel box in the 2000 px image, uses macOS sips), then `sips --resampleWidth 1400 OUT --out OUT` to enlarge. Work on strips of about one third of a line at a time (the 413 lines are very dense: use quarter lines there). Crops go in `output/florence_ciphers_2026-11-28/nucci_round3/helper_<your letter>_crops/`. No Python image library is installed; use sips.

Notation, one output line per manuscript line, prefixed with the line number `L01:`:
- each figure as written, no spaces (a space only for a visible gap);
- `-` after a 4 under the dash rule; a dot BELOW a figure: `.`; a dot or tick ABOVE a figure: `^` right after it (`4^`, `6^`);
- uncertain: `[4/8]`; unreadable: `?` per figure (or `[?n]`); struck or corrected: `[del:5]`, `[corr:5>7]`; small figures written above the line: `{above:30}`; clear words in braces.
- Be especially careful with dots and ticks above figures: record every one you see.

Output: one file per page, `output/florence_ciphers_2026-11-28/nucci_round3/transcripts/<letter>_<page id>.txt`, short glyph notes at the top, and at the end `COUNT: <figures> figures, <dashes> dashes, <dots above> dots above, <uncertain> uncertain` plus one line on how sure you are. Work in the table's order and save each page as you finish it (so a partial job is still usable).

Do not try to decipher, group into pairs, or guess at meaning. Report back (under 150 words) with the file paths, the counts, and the figure forms you found hardest.
