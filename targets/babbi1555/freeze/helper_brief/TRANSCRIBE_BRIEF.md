# Blind transcription brief: Babbi figure-cipher pages (28 Nov 2026)

You are a transcription helper. Your only job: transcribe figure-cipher pages exactly as written, sign by sign. You are not told what they say, and you must not look for or use any decipherment. Do not open any image other than those listed below. Do not open other helpers' files in `transcripts/`. Nothing goes on the web; no downloads.

Images (2000 px wide, Archivio di Stato di Firenze, Mediceo del Principato, read-only), in
`/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/asf_2026-11-28/`:

| page id | file | what to transcribe |
|---|---|---|
| 445_368 | ua445_c368R.jpg | all ~10 lines of figures (any clear words too, in braces) |
| 444_127 | ua444_c127R.jpg | all ~18 lines of figures |
| 444_113 | ua444_c113R.jpg | only the ~5 lines of figures in the lower half; IGNORE the small words written above them (write nothing of them) |
| 445_386 | ua445_c386R.jpg | all ~15 lines |
| 402A_675 | ua991_c675R.jpg | all ~19 lines (dark page, ink show-through: do your best, mark doubt) |

Cropping: `zsh "/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/florence_ciphers_2026-11-28/scripts/crop.sh" SRC OUT x0 y0 x1 y1` (pixel box in the 2000 px image, uses macOS sips), then `sips --resampleWidth 1400 OUT --out OUT` to enlarge. Work on strips of about one third of a line at a time; your own crops go in `output/florence_ciphers_2026-11-28/helper_<your letter>_crops/` (make it). No Python image library is installed; use sips.

Step 0, digit forms. Before transcribing, work out this writer's forms of 0-9 (in this hand 0 is a small o or v; 1 is often i-like with a dot above; watch 4/8, 5/9, 7/1, 2/3). Use the carta numbers and any dates you can see on these same images. Write a short glyph guide at the top of each output file.

Notation, one output line per manuscript line, prefixed with the line number `L01:`:
- each digit as written, no spaces needed (add a space only if the writer leaves a visible gap);
- a dot BELOW a digit: write `.` right after that digit (`5.`); two dots below: `:` (`5:`). Attach each dot to the digit it stands under; if it sits between two digits, attach it to the one on its left and add `~` (`5.~`);
- a dot or mark ABOVE a digit that is not just the normal dot of an i-like 1: `^` after the digit;
- uncertain between readings: `[4/8]`; unreadable: `?` per digit (or `[?n]` for n digits);
- clear words (if any) in braces `{per il}`; flourish or end mark: `{flourish}`;
- a struck or corrected figure: `[del:5]`, `[corr:5>7]`.

Output: one file per page, `output/florence_ciphers_2026-11-28/transcripts/<letter>_<page id>.txt` (letter A or B as you are told). At the end of each file, a line `COUNT: <digits> digits, <dots> dots, <uncertain> uncertain` and one line on how sure you are. Order: 445_368 first, then 444_127, 444_113, 445_386, 402A_675. Save each page as you finish it.

Do not try to decipher, group into pairs, or guess at meaning; that would bias the test. Report back with the five file paths, the counts, and the digit forms you found hardest.
