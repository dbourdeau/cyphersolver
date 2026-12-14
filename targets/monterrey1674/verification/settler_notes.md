# Image settler notes, m1674

## Round 5 (3 Dec 2026)

Time spent: about 2 hours. I read only the brief, the transcription conventions, the sign chart, the disputes files, the readers' cipher files (reader C only for t3 and t5) and their Round 5 notes, and the cipher page images: 338R, 294R, 295L, 302R, 303L, 307R and 308L. I opened no key, decode, reading, alignment, holdout, translation file or translation page. Nothing left the machine.

Method:
- Line positions were measured by hand from y-ruled strips (crops/ys_*.png) and saved in scripts/pages.json.
- I looked at row crops at 2.6x (r_*.png), token crops at 4x (tok_*.png) and zooms (z*.png); the m_*.png files are montages of these.
- Crops and scripts are in m1674/settler/.
- In t3 and t5, decision `A` means the brief's column A, which is reader B's file, and `B` means reader C's file.
- In doubt rows, `A` means the agreed reading stands.

### Counts
| file | A | B | other | undecided | same sign | rows |
|---|---|---|---|---|---|---|
| h3 (A vs B) | 4 | 3 | 5 | 0 | 4 | 16 |
| t4 (A vs B) | 66 | 26 | 8 | 5 | 11 | 116 |
| t3 (B vs C) | 75 | 20 | 2 | 2 | 0 | 99 |
| t5 (B vs C) | 18 | 22 | 0 | 3 | 1 | 44 |
| all | 163 | 71 | 15 | 10 | 16 | 275 |

### Patterns
- 97 vs 47, and 97 vs 94: the first figure has an open, angular head, which is the writer's 4. The 9 has a closed round head. So 47 and 94 win: in t5, 12 rows for 47 and one for 46; in t4, rows 22, 61, 70, 72, 98 and 99.
- t4 ~21, ~31, ~41 against ~24, ~34, ~44: the second figure is a 1 crossed by the strike, which makes a + shape, not a 4. Reader A wins these 18 rows.
- t4 comma against point: the marks have a tail running below the line, so they are commas (A).
- Several t4 rows read "g" before 93; that g is the long tail of the 9 itself, so it goes to B.
- Same sign:
  - The tall looped stem with a crossbar: A writes #tl, B writes t. The chart name is #tl.
  - g with a dot, written g^ or gi.
  - The tall "(" stroke without a bar: A writes l, B writes (.
  - The closing sign of two looped long s strokes with a bar: A writes #sbar, B writes ff.
- h3 row 8 is a tall stem with a crossbar (B), not a plain l. h3 rows 2, 4, 9, 10 and 12 are split decisions ("other").
