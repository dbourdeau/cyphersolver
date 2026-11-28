# Blind transcription brief: Medoro Nucci figure-cipher pages (28 Nov 2026)

You are a transcription helper (A or B, as you are told). Your only job: transcribe figure-cipher pages exactly as written, sign by sign. You are not told what they say, and you must not look for or use any decipherment. Open ONLY the four images listed below; several other images in the same folder are decipherments, and opening them would spoil the test. Do not open other helpers' files. Nothing goes on the web; no downloads; no helper agents of your own.

Images (2000 x 2829 px, Archivio di Stato di Firenze, Mediceo del Principato, read-only), in
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`:

| page id | file | what to transcribe |
|---|---|---|
| 394A_1150r | ua982_c1150R.jpg | all lines of figures (about 28), and the clear lines at the end in braces |
| 394A_1152r | ua982_c1152R.jpg | all lines of figures (about 32), and the clear lines at the end in braces |
| 395_130r | ua983_c130R.jpg | ONLY the first 10 lines of figures (from the top of the block); stop after line 10 |
| 413_625v | ua1005_c625V.jpg | ONLY the 8-9 lines of figures at the top; ignore the clear text below and the mirror-image show-through |

Cropping: `zsh "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/scripts/crop.sh" SRC OUT x0 y0 x1 y1` (pixel box in the 2000 px image, uses macOS sips), then `sips --resampleWidth 1400 OUT --out OUT` to enlarge. Work on strips of about one third of a line at a time; your crops go in `output/florence_ciphers_2026-11-28/nucci/helper_<your letter>_crops/` (make it). No Python image library is installed; use sips.

Step 0, figure forms. Before transcribing, work out this writer's forms of 0-9 from the carta numbers (1150, 1152, 130), the dates in the clear endings (for example "1549") and the figures themselves. Watch 4/8, 5/9, 7/1, 2/3, 0/6. Some figures carry a horizontal stroke or dash after or through them (for example a "4" followed by a dash); decide whether that stroke is part of the figure or a separate mark. Write a short glyph guide at the top of each output file.

Notation, one output line per manuscript line, prefixed with the line number `L01:`:
- each figure as written, no spaces (add a space only for a visible gap);
- a horizontal dash or stroke after a figure that is NOT part of the figure: `-` right after it (`4-`);
- a dot BELOW a figure: `.` right after it; two dots: `:`; a dot or mark ABOVE a figure (not the normal dot of an i-like 1): `^`;
- uncertain between readings: `[4/8]`; unreadable: `?` per figure (or `[?n]` for n figures);
- a struck or corrected figure: `[del:5]`, `[corr:5>7]`; an overline over a group: `{over:...}` around the figures;
- clear words in braces `{di Venetia ...}` (transcribe the clear ending lines as best you can; they are not secret).

Output: one file per page, `output/florence_ciphers_2026-11-28/nucci/transcripts/<letter>_<page id>.txt`. At the end of each file a line `COUNT: <figures> figures, <dashes> dashes, <dots> dots, <uncertain> uncertain` and one line on how sure you are. Order: 394A_1150r, 394A_1152r, 395_130r, 413_625v. Save each page as you finish it.

Do not try to decipher, group into pairs, or guess at meaning. Report back (under 150 words) with the four file paths, the counts, and the figure forms you found hardest.
