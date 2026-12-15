Settling transcription T3: Wellington letters of 1922 (CEHM DCXXI.6.624.1, DCXXI.7.647.1, DCXXI.7.657.2)
Settler: Claude (AI agent, Opus), working from the images in sources/raw/narvaez_push_2026-11-25/cehm/ and from T1/, T2/, settle/group_disagreements.txt and scripts/signs.py only. No other project file was opened. Nothing was deciphered, and meaning was not used to choose any cipher sign. No web access.
Start: Sat Nov 28 12:48:12 EST 2026
End:   Sat Nov 28 13:10:12 EST 2026 (README written straight after)

Files
- groups_settled.tsv: T1's 89 rows and ids (T1's row splitting kept), with disputed signs replaced by the settled reading and a new last column "settle_notes" ("settled: T1 x, T2 y, read z" for each disputed sign, and "doubt check" notes for signs either transcriber marked doubtful).
- slips_624_657_settled.tsv: image, line, text, notes. Line numbers follow T1. On 657.2.0002 the pencil number at the top is given as line 0 (T2's line 1), so T2's line numbers on that image are one higher than here.
- slip_647_settled.tsv: the 647.1.0001 slip, settled separately. Its points are recorded only in its own notes column, not here.
- crops/: every crop used (names start with the letter or slip they show).

How I checked
- Crops made with python3 -I and PIL (PIL path added inside the script). Views used: plain enlargement; contrast-stretched colour with saturation x2.5 (pencil shows green-grey, red ink red, purple ink blue); red-minus-green (removes grey pencil and purple ink, keeps red typing); green channel or greyscale for purple typing and pencil slips; for a few letters a numeric map of red-minus-green per pixel, to see whether a stroke is red ink or pencil.
- Each disputed red letter was compared with clear letters of the same red typeface on the same page: X and Y of XLDY..., K of KDDVLG..., G and C of KDDVLG..., the curled-tail Q of VRNEPLMOGQHB and of NRUIOQONCQR (real Q in these runs have a distinct dark curled tail; every disputed Q/O turned out to be an oval crossed by a pencil diagonal, without that tail).
- Digits on 624.1.0003 were compared with the 5 of the following "-05-" (5 has a short top-left stem, 3 has none).
- Sign counts were rerun with the rule in scripts/signs.py after settling: L3 256, L4 258, L5 non-red 569 (as T2; T1 had 570 because of the blot), L5 red 215.

Group disagreements (from group_disagreements.txt; ids are T1's, T2's id in brackets)
1. L3.11 (L3.11), line 5 "L-3-2-24-??-05": T1 35 (alt 33), T2 55 (5[5|3]). Read 5[5|3]. First digit has the short top-left stem of a 5, top bar not inked. Second digit shows only its bowl, which starts at the left as in a 5; top missing, so 3 is not excluded and the doubt mark stays.
2. L5.25 (L5.26), 5th letter: T1 N (alt U), T2 U (alt N). Read U. The red-only view shows a round bottom; the N diagonal is pencil.
3-5. L5.26 (L5.27), XR..VJ.HNXD (the script listed a deletion, an insertion and a replacement). 3rd letter: T1 K overtyped, T2 N overtyped. Read N, overtyped ({N^?}): red map shows two upright stems under a heavy bright top, and no K arm meeting the stem. 4th letter: T1 N, T2 E (alt A). Read E: red stem with top, middle and bottom arms, crossed by pencil. 7th letter: T1 X, T2 Y. Read Y: red V on a single stem with foot serif; the X's lower-left limb is pencil. Settled group XR{N^?}EVJY[H|N]NXD, 11 signs as in both.
6. L5.27 (L5.28), 10th letter: T1 Q, T2 O. Read O (no tail; the tail is a pencil diagonal running past the letter). I also checked "DNHHR": there is only one letter between N and R; the doubling is pencil.
7. L5.35 (L5.36), 10th letter: T1 K, T2 X. Read X: two crossing diagonals with serifs at all four ends, no upright stem.
8. L5.40 (L5.41), 7th letter: T1 R (alt P), T2 P (alt R). Read P: the leg is a pencil stroke that starts above the letter and runs below the line.
9. L5.42 (L5.43), 2nd and 3rd letters: T1 N G, T2 U C. 2nd read U (red-only view, the N diagonal is pencil). 3rd NOT settled, left [C|G]: its right side lies under a near-vertical pencil stroke, so a G spur can be neither seen nor excluded; the red-only view looks more like C.
10. L5.48 (L5.49), 5th letter: T1 Q, T2 O (alt Q). Read O (pencil diagonal, no curled tail). The 6th and 10th letters are real Q with curled tails.
11. L5.51 (L5.52), 1st letter: T1 N (alt H), T2 H (alt N). Read H: two red stems with a red crossbar at mid height; the diagonal is dark pencil.
12. L5.66 (L5.68), 4th letter: T1 Q (alt O), T2 O (alt Q). Read O: plain red oval; the tail-like mark is grey pencil.
13. L5.65 (L5.67), between 02 and 27: T1 counts a sign "?" ({?^-?}), T2 no sign ({-^?}). Read as T2: a hyphen at the same height as the other hyphens in the line is struck over a round character of capital height, wider than the digit 0, with a small inner loop in its upper half. Written {-^?}, so it is not counted as a sign. What lies under the hyphen is left open.
Result: 13 disagreement entries (14 disputed signs). 12 entries settled outright; 1 entry (L5.42) half settled, with 1 sign (C/G) left as a doubt. So 13 of 14 signs settled, 1 left as a doubt.

Doubtful signs (marked by either transcriber) reviewed; my reading is in settle_notes
- Marks kept as overtypes/doubts after looking: L3.09 {4^?}; L3.10 {7^?}, {E^?}; L3.11 {J^?}, {4^?}, {K^?}, {N^?}, [24|21] (read 24), L (T2 [L|E]: read L); L4.01 {N^?}, "+" (T2 [+|-]: a hyphen with a vertical stroke, separator either way); L5.03 {N^?}; L5.06 {E^?} (bottom arm present, so E not F); L5.09 [5|?] (read 5) and {N^?}; L5.11 H (T1 {H^?}: H clear, typed dark purple-black while the rest of the run is red); L5.15 + (T2 [+|-]: clear +); L5.21 X[K|Y]K (not settled, notes give what the red map shows); L5.23 K (T1 {K^?}: K clear, the extra curved stroke is handwritten); L5.26 and L5.27 [H|N] (H most likely); L5.29 T (T2 [T|I]: T clear); L5.30 {2^?}; L5.32 {3^?}; L5.39 {N^?}; L5.41 {N^?}; L5.52 {Z^2?}; L5.59 {N^?}; L5.60 {F^?}; L5.62 {5^?}.
- Marks added from T2 where the image shows the heavy overtype: L5.28 VR{N^?}, L5.34 {N^?}NS, L5.38 TR{N^?}T, L5.48 {N^?}, L5.67 O{N^?}.
- Doubt mark added with O first where both had Q but T2 marked [Q|O] and the image shows an untailed oval: L5.37 KDDVLG[O|Q]ECV, L5.42 KU[C|G][O|Q]ECV.
- Marks removed because the image is clear: L5.38 [E|F] -> E; L5.67 [P|R] -> P.
- groups_settled.tsv now holds 37 doubt or overtype marks.

Slips 6.624.1 and 7.657.2: differences of letters, words or accents (dash, spacing and line-end "-" differences ignored)
624.1.0001
- l.8: T1 "grupos" (faint letters unread), T2 "grupos [de]". Read [de]: a very faint d and e, and a further faint mark; probably erased.
- l.11: T1 junta, T2 Junta. Read Junta (J at the height of the l of "la").
657.2.0001
- l.1: T1 Tom[á|a]s, T2 Tomas. Read Tomás: a short slanting pencil stroke rises from the top of the blot in accent position.
- l.3: T1 Mendo[z|za], T2 Mendez. Read Mendo[z|za]: the letter after d is a closed loop (o), not the writer's open looped e; final z with a long tail, no separate a seen (T1's doubt kept).
- l.5: T1 Castilla, T2 Castillo. Read Castilla (final a with its right down-stroke).
- l.7: both first read Barilos (T1 Ba[ri|vi]los, T2 [Barilos|Bavilos]). Not settled; doubt kept.
- l.11: T1 M[o|i]llán, T2 [Mollán|Mollan]. Read Mollán (closed o, accent visible).
- l.14: T1 [S|L]eavell, T2 [Seavell|Searell]. Read S, and Sea[v|r]ell (v most likely, r kept).
657.2.0002
- top: T1 note [1152|1132], T2 line "1132". Read 1132 (3, not 5), given as line 0.
- l.2: T1 Amigo, T2 amigo. Read Amigo (tall capital A stroke).
- l.3: T1 "aprehención fue", T2 "[aprehención|aprehensión] fué". Read aprehención (open c) and fu[e|é] (stroke above the e may be an accent or the lead-in of the next l).
- l.12: T1 policiacos, T2 policiaco. Read policiacos (final small loop with tick, the writer's s).
- l.15: T1 note only, T2 "[struck]" in text. A short struck word after "clave.", illegible; marker kept in text.
- l.16: T1 "por, ud", T2 "por ud" with a comma-like mark noted. Read "por, ud" (separate descending stroke).
- l.17: T1 junta, T2 Junta. Read Junta (J at full ascender height, no dot).
- l.18: T1 "ya" (blot over ya), T2 "y ya". Read "ya": one y, then a blotted a.
- l.20: T1 pa[r|rt]te, T2 [padre de|parte de]. Not settled: written pa[rt|dr]de. The word ends "de" (looped d and e), not "te"; the middle letters are written over each other under a t-bar.
- l.21: T1 junta, T2 Junta. Read junta (j below ascender height, with dot).
- l.22: both acatlan (T2 alt acaltan). Read acatlan (first tall stroke unlooped t, second looped l).
657.2.0003
- l.12: T1 One[sí|á]-, T2 Oneca-. Read One[cá|sí]-: open c as in "Francisco" (the writer's s is peaked), then a round a with a steep stroke above it.
- l.13: both González (T2 alt Gonzáles). Read González.
- l.14: T1 "garcía vigil", T2 "garcia Vigil". Read garcía (slanting accent over the i) and [v|V]igil (a tall looped stroke before a small v; case left open).
- l.22: T1 "que ... esta.", T2 'que ? esta"'. Read 'que ... esta" -': line struck through, middle word illegible; after "esta" a small raised tick (quote-like, not a full stop on the line), then a dash.
Result: 23 points compared. 16 settled outright; 7 left with a doubt mark (Mendo[z|za], Sea[v|r]ell, fu[e|é], pa[rt|dr]de, One[cá|sí], [v|V]igil, and Ba[ri|vi]los, a doubt both transcribers shared with the same first reading).

Slip 7.647.1.0001
Settled separately in slip_647_settled.tsv; every point, with T1, T2 and my reading, is in that file's notes column. 5 points: 3 settled, 2 left with a doubt mark.
