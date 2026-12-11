# Blind transcription brief, Nucci round 4 (29 Nov 2026)

You are transcription helper A or B (as you are told). Your only job: transcribe a figure-cipher letter exactly as written, sign by sign. You are not told what it says, and you must not look for or use any decipherment. Nothing goes on the web: no downloads, no helper agents of your own. Do not open the other helper's files.

Images (2000 x 2829 px, Archivio di Stato di Firenze, Mediceo del Principato 401, read-only), in
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`.
Open ONLY these two images: `ua989_c177R.jpg` and `ua989_c177V.jpg`. **Never open ua989_c178R.jpg or ua989_c178V.jpg** (they are the decipherment; opening them would spoil a test), nor any other image in that folder.

| page id | file | what to transcribe |
|---|---|---|
| 401_177r | ua989_c177R.jpg | every figure line, top to bottom. L01 is the first figure line under any address or heading; number them L01, L02, ... Copy clear words (address, date, signature) in braces on the line where they stand, or as a note. |
| 401_177v | ua989_c177V.jpg | every figure line, numbered V01, V02, ... If the page has no figures (blank, a docket or show-through only), say so and transcribe nothing. Ignore mirror-image show-through. |

Glyph forms: this is the same writer and figure system as pages already transcribed. Read the glyph guide at the top (lines 1-20 only) of `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci/transcripts/S_394A_1150r.txt` and use the same labels and the same DASH RULE. Note any shape that does not fit it. Do not read anything else in the florence_ciphers folders.

Cropping: `zsh "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/scripts/crop.sh" SRC OUT x0 y0 x1 y1` (pixel box in the 2000 px image, uses macOS sips), then `sips --resampleWidth 1400 OUT --out OUT` to enlarge. Work on strips of about one third of a line at a time. Crops go in `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round4/helper_<your letter>_crops/`. No Python image library is installed; use sips.

Notation, one output line per manuscript line, prefixed with its number (`L01:` or `V01:`):
- each figure as written, no spaces (a space only for a visible gap);
- `-` after a 4 under the dash rule; a dot BELOW or low after a figure: `.`; a dot or tick ABOVE a figure: `^` right after that figure (`4^`, `6^`, `2^`). If a dot stands above a two-figure group, put `^` after the figure it is over, and say which in a note if unsure;
- uncertain: `[4/8]`; unreadable: `?` per figure (or `[?n]`); struck or corrected: `[del:5]`, `[corr:5>7]`; small figures written above the line: `{above:30}`; clear words in braces.
- Be especially careful with dots and ticks above figures: record every one you see. Also take care with doubled figures, and with 1 against 5, 3 against 7, 0 against 9.

Output: one file per page, `/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/nucci_round4/transcripts/<letter>_<page id>.txt`, with short glyph notes at the top (lines starting with `#`). At the end: `COUNT: <figures> figures, <dashes> dashes, <dots above> dots above, <uncertain> uncertain`, plus one line on how sure you are. Save each page as you finish it.

Do not try to decipher, group into pairs, or guess at meaning. Report back (under 150 words) with the file paths, the line counts, the counts, and the figure forms you found hardest.
