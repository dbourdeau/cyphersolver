# Blind re-reading brief, second pass (word list in an unknown stroke script)

You are one of two independent transcribers. Copy signs exactly as they look. Do NOT try to decipher, guess a language,
or make words. Do not read, list or search any other file in `output/screen_rebels_2026-12-25/` (its other files hold
another reader's notes, and reading them would spoil the test), nor `research/`, nor any `view/` folder. Use only this
brief, `regions.tsv`, `crop.py`, the frames named below, and your own folder.

**Source.** Two microfilm frames (US National Archives M254, reel 6), native TIFFs:
`sources/raw/screen_rebels_2026-12-25/m254/M254-006-1054.tif` and `...-1052.tif`. A captured notebook page: columns of
short entries in a script made of vertical strokes with bars and dots, plus a few signs that look like Latin letters.
Each column has a plain capital letter as its heading. Entries run one per line; some lines carry two groups.

**How to work.** For each region in `regions.tsv` (R01-R27) run, from the project root:
`python3 output/screen_rebels_2026-12-25/blind/crop.py R03 <your folder>/crops` and open the pieces (Read tool).
Go up to `3` for the scale argument where strokes crowd. You may also view a reduced whole frame for orientation.
Look also for any entries outside the regions and add them as region `RX` with a note of where they are.

**Notation** (one entry per line; separate signs with one space; write ` / ` for a clear gap between two groups in one
line):
| code | sign |
|---|---|
| `I` `II` `III` `IIII` ... | plain vertical strokes standing together; write as many `I` as there are strokes in one cluster. If a visible gap splits a run of strokes, write separate clusters (`II III`). |
| `aI` | stroke with a short bar on its LEFT (like a reversed hook or ⊣) |
| `Ib` | stroke with a short bar on its RIGHT (⊢) |
| `aaI` | stroke with two short bars on the left |
| `Ibb` | stroke with two short bars on the right |
| `X` | stroke crossed by one bar running both sides (†) |
| `XX` | stroke crossed by two bars (‡) |
| `.` | a lone dot |
| `:` | two dots one above the other, no stroke |
| `.I` | stroke with a dot above; `I.` stroke with a dot below; `:I` stroke with dots above and below |
| `{c}` `{u}` `{g}` `{F}` `{T}` `{L}` `{b}` ... | a sign that looks like that Latin letter (keep its case) |
| `{Oan}` | plain handwriting in ordinary letters: copy it inside braces |
| `?` | a sign you cannot read; `[I|aI]` two readings you cannot choose between, likelier first |
If a sign fits none of these, give it a new code `Zn` (Z1, Z2 ...) and describe it in your sign table.
The column's own heading letter: write it on the first line of the region as `HEAD: C` (or `HEAD: none`).

**Deliver in your folder:**
1. `transcription.tsv`: columns `region`, `line`, `signs`, `note` (line numbers from the top of each region; note any
   damage, overwriting, a sign added above the line, or doubt).
2. `signs.md`: every code you used, with how many times, and the crop file and line of a clear example.
3. A last line in `signs.md`: time spent and which crops you could not read well.
Then report in under 150 words: number of entries, number of `?`, and the hardest places. Do not compare with anyone.

## Second pass: what is different
- Copy ONLY the lines in `blind/P2/lines.tsv` (region, line number from the top of the region; slips count their own
  lines; in R24 a short inserted line under line 8 counts as line 9). Work at native resolution, scale 4-10.
- Use the common codes of `blind/frozen/ADJ_classes.md` (D3, D4, SEV, CROSS, V, PDESC ...).
- New marks: `~` right after a sign that has an overline, tilde or wavy stroke above it (e.g. `Ib~`); `^` right before a
  sign written above the line. `{u}` only when two strokes are joined at the foot; `II` only when they stand apart.
- For runs of plain strokes, count strokes from an ink profile if they crowd, and mark gaps.
- Allowed files: `blind/BRIEF.md`, `blind/P2/BRIEF_P2.md`, `blind/P2/lines.tsv`, `blind/regions.tsv`, `blind/crop.py`,
  `blind/frozen/ADJ_classes.md`, the two TIFFs, and your own folder. Nothing else in `output/screen_rebels_2026-12-25/`.
- Deliver `transcription.tsv` (region, line, signs, note) and a report under 120 words.
