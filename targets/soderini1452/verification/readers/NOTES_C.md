NOTES: blind reader C12, slip R3788 (img23059.jpg)

Start 2026-12-11 19:44:53 EST; end 2026-12-11 ~20:15 EST.

Files opened (only these):
- DECODE image img23059.jpg of record R3788 (slip; turned 180 deg in memory, working copies in work/)
- DECODE image img31128.jpg of record R5699 (key page, shapes only: top table and lower list signs; no values read or used)
- k12/GLYPHS12.md (sign names)
Nothing else in  was opened; the project was not searched.
Python: /usr/bin/python3 -I; Pillow loaded by explicit sys.path entry to the user site-packages (-I hides it). Scripts in this folder (prep, crop, zoom2, zoom3, chan, pieces*, sheet, ksheet, count). Working images in work/ (local only; licensed image derivatives, do not commit).

Method:
- Rotated 180 deg. Blue-channel row-darkness profile gave 9 line centres (rotated y): ~495, 690, 915, 1135, 1335, 1540, 1720, 1895, 2070 (lines slope upward to the right by 40-100 px; pieces were locally re-centred).
- Each line cut into 8-11 overlapping pieces (450-700 px wide), enlarged to 1300 px. Lines 1-5 (faint) read in the blue channel with autocontrast + gamma 1.6, also Gaussian-smoothed blue, background-subtracted (G+B)/2, a 5-channel comparison strip, and plain colour; doubtful signs zoomed 3-6x. Lines 6-9 (dark) read in greyscale autocontrast.
- Duplicates in overlaps removed by rotated x position (positions kept in draft_lines.txt / my notes).
- Look-alike signs checked on contact sheets of all their instances (cap/n, venus family, six/curl6, o=, 8-shapes, p/o/A/drt) and against the key-page table shapes. This mapped: the key's x-with-loop = loopx; key "o=" = oeq (all 12 slip "o=" signs have parallel tails, so oeq, not the open ∝ alpha); key straight-ascender circle = oasc; key ∂ = drt; key Z-column loop on two crossed legs = Rx (GLYPHS order).

Sign counts per line (tokens = everything on the line; signs = tokens minus Latin-letter words and ^marks; doubtful = name?; illegible = [?]):
L01 45 tokens, 43 signs, 2 above-line marks, 2 doubtful, 1 illegible
L02 41 tokens, 39 signs, 2 Latin words, 3 doubtful
L03 46 tokens, 44 signs, 1 Latin word, 1 above-line mark, 4 doubtful
L04 43 tokens, 42 signs, 1 Latin word, 5 doubtful
L05 47 tokens, 46 signs, 1 above-line mark, 5 doubtful, 1 illegible
L06 41 tokens, 40 signs, 1 Latin word, 2 doubtful
L07 41 tokens, 36 signs, 5 Latin words, 4 doubtful
L08 40 tokens, 38 signs, 2 Latin words, 2 doubtful
L09 41 tokens, 39 signs, 2 Latin words, 2 doubtful
TOTAL 385 tokens: 367 signs, 14 Latin-letter words, 4 above-line marks; 29 doubtful, 2 illegible.

Latin-letter words in braces: {solet} x5 (first letter a long s, no crossing stroke; L02, L03, L07, L08, L09), {et} x5 (L06, L07 x2, L08, L09), {cur} x2 (L02, L04; doubtful: could instead be signs c + n/u + an r-like hook), {ne} (L07), {a} (L07).

NEW signs (each defined once):
- NEW:flagA  large faint left-margin sign of L01: two Lambda legs, a slanted parallelogram (flag) attached at upper right, a dot under the right leg. Larger than text signs.
- NEW:trefoil  three small closed loops in a triangle (two below, one above); L01, L05 (L05 one has a faint stem above).
- NEW:Abar  a capital A/Lambda shape under a long horizontal bar (L02). Not pi (legs meet at the top).
- NEW:phi  a circle crossed by a vertical stroke that runs through it and below it (L03 second one also rises above it); no crossbar. L03 x2.
- NEW:dash  a short heavy oblique dash above the line (used as ^NEW:dash): L01 x2, L03 x1.
- NEW:cstem  an open c-shaped bowl whose top curls back, with a stem descending from its lower right; joined by a stroke to the following plus (L05, L07; always followed by plus).
- NEW:eback  a 3-like reversed c with a short bar entering its middle from the left (like Э); L05, with a dot above (^dot).
- NEW:S  a plain S-shaped stroke (letter-S-like, sometimes long); L06, L07 x2, L09.
- NEW:longbar  a long, slightly rising horizontal stroke at line end (L06, L07).
- NEW:9  the figure 9: round bowl with a stem curving down and to the left (L07).
- NEW:slash  a thin light oblique stroke / (L07, between {a} and perp).
- NEW:G  a capital G: C-shape with an inward bar at the lower right (L08 line end; possibly the plain 6 written open).
- NEW:ezh  a 3/ezh shape with a long tail to lower left, attached right after curl6 (L09).

Hardest naming decisions:
1. oeq vs alpha: all "o=" signs have two parallel tails attached top and bottom (matches key oeq), named oeq. Two loop-with-short-tail signs (L05 faint, L07 after bbar) named alpha?.
2. loopx: frequent sign = loop at right, short arm up-left, long tail down-left (matches key x-with-loop). Where it overlaps a preceding q (L05, L06) I wrote "q loopx?"; it may be one combined sign.
3. drt vs oasc: circle with straight vertical ascender = oasc (L02, L05); bowl with stem leaning/curling left = drt (L05 dark one certain; L04, L05 x2, L07 doubtful).
4. six vs curl6: L04 b-shape with straight stem = six; L05 and L09 hooked/arched tops = curl6; L06 blob-topped diagonal stem = curl6?.
5. Tall upright 8 (L02, L07) named deltaloop? (key ẟ); flat-topped 8 in L07 "S 8" named g8?; small level double loops = inf.
6. cap vs n: round symmetric arches = cap (L01 x2, L03, L04 x2, L06, L07, L08); small angular n with entry stroke = n (L02, L04).
7. venus family: circle on cross = venus; L02 x~3720 has no visible crossbar (paper crack runs through) = venus?; L08 and L09 have a q-like bowl with a slanted cross on the stem = venus?.
8. Two verticals crossed by one bar (never two bars) named hh throughout; two bare verticals named dbar.
9. Loop-on-crossed-legs (L04, L08) named Rx because it matches the key's Z-column sign, which GLYPHS lists as Rx after A.
10. Pair of large dots = dots2; three dots in a triangle = dots3; dot + vertical + dot written "dot istrokedot".
Faintest stretches: L01 x 560-800 ("c? [?]": a large C then faint minims, lighter ink), L04 start, L05 x 950-1420 ("alpha? 7? oplus drt? [?]").
