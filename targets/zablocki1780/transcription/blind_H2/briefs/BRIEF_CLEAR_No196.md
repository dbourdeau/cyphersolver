# Brief: transcribe one French despatch copy as written, v1.0 4Dec2026

You are given scans of ONE late-18th-century diplomatic despatch in French, a fair copy made in Warsaw of a letter sent from Berlin. Your job is a diplomatic transcription: copy the text exactly as written, line by line. Do not translate, modernise, correct or complete it. Do not search the web or use any other source. Work only with the images in this folder and write only your own output files.

## The document

- Archive: AGAD Warsaw, Zbiór Popielów 373 (ZbPop 373), a volume of Warsaw copies of despatches from Berlin.
- This despatch: No 196, dated (by an index made from thumbnails, not checked) 12 May 1791.
- Images: z373_s302.jpg, z373_s303.jpg, z373_s304.jpg, z373_s305.jpg, z373_s306.jpg, z373_s307.jpg, z373_s308.jpg, z373_s309.jpg
- Image names: z373_s<scan>.jpg is a whole scan (one page, or an open double page: L = left, R = right). z373_s<scan>L.jpg or ...R.jpg is one page cut from a scan. All images are whole scans.
- The copy starts at its heading ("N° 196" at the left, "Berlin ce ..." and usually "reçue ..." at the right). The images may also hold other items: a second letter of the same date with its own "Berlin ce ..." heading, an "Annexe au N° 196", or a copy of another document. Transcribe the numbered despatch first. Then transcribe, as separate parts, any item of the same date or marked as annexe to No 196; start each part with a `# PART:` line giving its heading as written. For a copy of another person's document (e.g. "Copie de ..."), write only its heading and length in a `# PART (not transcribed):` line. Stop at any item with another number or another date, and list it in a # line only. If the text runs on past the last image you were given, stop there and say so.

## What to write

One file: `CLEAR_No196.txt` (UTF-8), in this exact format.

1. Header lines starting with `# `:
   - `# CLEAR_No196.txt  diplomatic transcription, Warsaw clear copy of Zablocki's Berlin despatch No 196`
   - `# Source: AGAD, Zbior Popielow 373, scans ...` and the pencil page numbers if you see them.
   - `# Heading as written:` the number, the place and date line, and the "reçue" line exactly as written.
   - `# Scans and pages:` one line per scan: what is on it (single page / double page, lines per page, blank, next item).
   - `# Line labels: z373_s<scan><L|R><nn>. L/R = left/right half of the image; single-page images are labelled R.`
   - `# Conventions:` as below.
   - `# Left out of the text lines:` heading, catchwords, signature, struck-through words, pencil numbers, stamps (all recorded in # lines).
2. Then one line per manuscript line: label, a space, the text as written:
   `z373_s580R01 Le Roi est parti hier pour Potsdam, où il restera`
   - Label = `z373_s` + scan number + `L` or `R` + two-digit line number from the top of the text on that page (the heading is not counted).
   - A remark about a line goes on the next line as a `#` comment: `# R04: 'veritablement' has 'ab' overwritten.`

## Conventions (state them in the header)

- Spelling, accents, capitals and punctuation as written; no modernising ("tems", "étoit", "vüe" stay).
- Long s and the long-s ligature as s / ss.
- Word division by sense where the scribe runs words together (write "la Porte" for "laPorte"), but keep the scribe's own two-word forms ("les quels").
- Superscript abbreviations written on the line: VMté, Mr., Pce, Cte, S.M.
- A doubtful word: `[word?]` with a # note on the next line. An illegible word: `[...]` with an estimate of letters in the note.
- Struck-through words and interlinear insertions: record them in # notes; put an inserted word in its place in the line and say so in the note.
- Initial I/J as the scribe writes it may be given as I; say so in the header.

## Rules

- No translation, no correction, no web, no other source, no other folder.
- Scratch files: name every crop or zoom you make crop_*.png, and delete only those. Never delete a file whose name starts with z (the given images).
- When done, freeze with ONE command: `(md5sum CLEAR_No196.txt; date -u) > FREEZE_CLEAR_No196.txt`
- Report in a few lines: pages, lines, doubtful words (counted by script), anything that stopped you.

## Output files

`CLEAR_No196.txt`, `FREEZE_CLEAR_No196.txt`. Nothing else.
