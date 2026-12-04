# Transcription notes: 1792 numeric despatches, D1 to D5

Independent transcription from the page images in `in/`, page sides as listed in `PAGES.txt`. No key used, nothing decoded.
Counts come from `scripts/count.py` (run with `python3 -I`), not by eye.

## Conventions used

- One output line per manuscript line; `# sNNNX` header before each page side.
- `{clear text}` for clear-text lines or words (openings, salutations, closings, signatures, the "Votre Majesté" in D5 s178L).
  A line that is only clear text is still one line in the file.
- `?` after a group: uncertain reading. `[?]`: illegible (none used).
- `^x` after a group: a small mark under or after it, as written. Marks seen: a, b, c, d, e, f, g, i, α, and `x` for a
  small cross-like or unread mark. `^x^a` etc. where two marks sit on one group. Many marks are written on a slanting
  stroke under the group (a fraction-like bar with the letter beneath).
- `-` / `--`: standalone dashes between groups as written (several are the writer's line-filler dashes).
- The long descender flourish on 6, 7 and 9 and the leading tail on many groups were ignored as letterform.

## Counts (script output)

| Desp | Page | Lines | Groups | ? | [?] | Marked groups | Dashes |
|---|---|---|---|---|---|---|---|
| D1 | s146R | 12 | 119 | 5 | 0 | 4 | 1 |
| D1 | s147L | 10 | 113 | 2 | 0 | 4 | 0 |
| D1 | s147R | 11 | 126 | 3 | 0 | 4 | 1 |
| D1 | s148L | 11 | 114 | 3 | 0 | 9 | 0 |
| D1 | s148R | 10 | 113 | 1 | 0 | 4 | 0 |
| D1 | s149L | 10 | 108 | 3 | 0 | 9 | 0 |
| D1 | s149R | 10 | 109 | 4 | 0 | 12 | 0 |
| D1 | s150L | 11 | 107 | 0 | 0 | 16 | 4 |
| D1 | s150R | 10 | 112 | 1 | 0 | 9 | 2 |
| D1 | s151L | 10 | 108 | 2 | 0 | 8 | 0 |
| D1 | s151R | 11 | 123 | 4 | 0 | 9 | 0 |
| D1 | s152L | 9 | 79 | 0 | 0 | 6 | 1 |
| **D1** | **total** | **125** | **1331** | **28** | **0** | **94** | **9** |
| D2 | s161R | 10 | 104 | 3 | 0 | 11 | 0 |
| D2 | s162L | 10 | 112 | 2 | 0 | 12 | 0 |
| D2 | s162R | 10 | 112 | 0 | 0 | 5 | 1 |
| D2 | s163L | 11 | 111 | 1 | 0 | 5 | 0 |
| D2 | s163R | 10 | 108 | 0 | 0 | 14 | 3 |
| D2 | s164L | 10 | 111 | 1 | 0 | 9 | 0 |
| D2 | s164R | 7 | 74 | 2 | 0 | 4 | 0 |
| **D2** | **total** | **68** | **732** | **9** | **0** | **60** | **4** |
| D3 | s167R | 10 | 99 | 1 | 0 | 8 | 0 |
| D3 | s168L | 10 | 110 | 1 | 0 | 8 | 0 |
| D3 | s168R | 10 | 110 | 1 | 0 | 9 | 0 |
| D3 | s169L | 11 | 114 | 1 | 0 | 11 | 0 |
| D3 | s169R | 11 | 130 | 4 | 0 | 14 | 0 |
| D3 | s170L | 10 | 113 | 0 | 0 | 9 | 0 |
| **D3** | **total** | **62** | **676** | **8** | **0** | **59** | **0** |
| D4 | s173R | 11 | 114 | 3 | 0 | 16 | 0 |
| D4 | s174L | 10 | 109 | 1 | 0 | 10 | 1 |
| D4 | s174R | 10 | 97 | 0 | 0 | 10 | 1 |
| **D4** | **total** | **31** | **320** | **4** | **0** | **36** | **2** |
| D5 | s177R | 11 | 96 | 0 | 0 | 10 | 0 |
| D5 | s178L | 10 | 105 | 1 | 0 | 9 | 0 |
| D5 | s178R | 11 | 116 | 1 | 0 | 8 | 2 |
| D5 | s179L | 12 | 145 | 1 | 0 | 10 | 1 |
| **D5** | **total** | **44** | **462** | **3** | **0** | **37** | **3** |
| **All** | | **330** | **3521** | **52** | **0** | **286** | **18** |

Lines include 9 lines that hold only `{clear text}` (D1 2, D2 1, D3 1, D4 2, D5 3), so 321 lines carry code groups.
Groups exclude dashes and `{clear text}`. Mark tallies (grep of `^…`): a 118, b 64, c 64, d 16, x 11, α 4, g 3,
e 1, f 1, i 1, and 3 double marks (x^a, x^d, α^b) = 286.

## Telling digits apart

The hand looks the same across D1 to D5 (one secretary): a small, upright cursive with a full stop after every group.

- **1 vs 7**: 1 is a short plain upright, often with a slight serif at the top. 7 has a horizontal top bar and a
  long descender that drops well below the line, often slanting left; in groups like 1117 or 2077 the 7s are the
  strokes that hang below the line. A short "7" with no descender does not occur; a long stroke below the line is 7.
- **3 vs 5**: 3 is open on the left with two rounded bowls (a "z"-like top on some). 5 has a flat top bar (often
  detached, sometimes a small hook rising above) and one belly; when the bar is faint 5 can look like 3 (the
  `?` on 525/535/515 type groups is mostly this).
- **0 vs 6 vs 8**: 0 is a small closed oval at x-height. 6 has a tall ascending loop that rises far above the line and
  often curls over the following digits (the long arc over 640, 689, 620 etc.). 8 is closed, two-chambered, usually
  inked heavier and slightly larger than 0; in blotted groups (1080, 2008, 2080) 0 and 8 are hardest to separate, and
  the reading follows the shape of the clearer copy of the same group on the page.
- **4**: an open, angular 4 with the cross stroke well to the right; sometimes looks like "u" or "H". It never has a
  descender, so 4 vs 9 is told by 9's long tail below the line.
- **2**: a "z"-like 2 with a flat base, sometimes written "?"-like (open top). 9 has a closed head and long tail.

## Odd things

- Corrections: s151L line 1 has `616^x 413^x?` (struck or overwritten groups, with 413 written again beside them);
  s150L line 5 `396^x^a 2047^x 535^x` and line 6 `433^x` carry small x-marks (possibly deletion marks); s168L line 9
  `75` is written over a struck digit; s168R line 2 `45^x?` and `482^x` are partly overwritten; s174L line 1 has a
  blotted 2107 (`2107?`).
- Some strings recur across pages and despatches (e.g. `1103 2030` in s148R, s162R, s163L; `2042 1206 1220^c 2068`;
  `2107 664 2093`; `614 482 640 614 482`). Noted as an observation only, not interpreted.
- Five-group strings with dashes: s150L lines 4 and 9 (`482 - 734 - 2107`, `2122 - 1211 - 2102`), s163R line 9
  (`1112 - 2060 - 2153 - 2001`), s150R line 5, s178R line 5 (`2137 - 1146`), s178R line 11 (`670 - 1123`).
- Clear words inside code lines: s146R line 2 end, s150L line 1, s152L line 8, s168R line 7 (start), s178L last line
  ("Votre Majesté" between 640 and 1080). s174R last line ends `--` then clear text.
- Short numbers: 70, 75, 78 are frequent two-digit groups; also 69, 89, 90, 116, 117, 118, 160, 20, 45, 48. Four-digit
  groups 3742, 3753-3767 and 2xxx/1xxx ranges. 2005 is written three times in a row with marks in s169R line 10
  (`2005^d 2005^x? 2005^d`) and twice in s173R line 6.
- D2 s161R: I first read the 2064 group as 2084 and 2061 as 2081; on zoom the middle digit is 6 (tall loop) in this
  hand, and I corrected them before writing.
- s164R ends with `69 894? 777` on a short last line; 894 could be 899/894.
- s179L line 1 ends `2100?` (last digit unclear, 2100 or 2103).
- No group was wholly illegible, so `[?]` is not used. Page edges near the gutter were checked on separate crops.
- Pages s173R, s179L, s152L were supplied as single sides; s162L, s163L, s167R and s173R needed fixed crops because the
  automatic line finder merged lines.
