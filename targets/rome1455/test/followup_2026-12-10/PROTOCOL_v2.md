# rome1455 follow-up: tests planned before any new evidence is opened (9 Dec 2026)

Written by an AI agent (Claude Opus 5.5) before fetching or viewing any Sforza key sheet or any further letter. The
frozen key is upstream `targets/rome1455/key.json` (main a8da9d36), hashed in `MANIFEST_v2.sha256` with this file.
Nothing in key.json is changed before these tests run.

## Values under test (all graded probable or guess in key.json, or probable second values)
Post-freeze: gl = r (guess), p = t (guess), 2 alone = b (probable), k^ = g, gam = t, gam^ = t, B^ = s, a = a,
H = null, phi = null (probable). Second values: s = h, u = h, bt = l, q = b, p = o, dd = p, + = b. Also y (no value;
readings use r, u or o).

## Test A: key sheets (ASMi Carteggio Sforzesco cart. 1591, 1597, 1598 on DECODE, about 208 key records)
1. Screen every key sheet for family E's alphabet using only the shapes of the frozen (sure) values:
   dvt = e, dvb = a, o = a, T = a, oo = i, w = i, e = o, 8x = o, rc = n, pib = n, B = s, bt = s, bx = l, q+ = l,
   m = r, p^ = t, h = t, 3 = d, 6 = d, s = c, pi = c, 3d = p, eq = p, 9 = u, 8/ = m, ii = h, dd = f, C = f, z4 = e.
2. A sheet is a MATCH if at least 15 of these 29 shape-value pairs appear on it with the same value and no more than 3
   of the shapes that appear on it carry a different value. A sheet with 8-14 agreeing pairs is a RELATIVE (an
   earlier or later state of the key, or a sister key); it is reported but used only as weaker evidence.
3. On a MATCH, each value under test is CONFIRMED if the sheet gives that shape that value (or lists it as a null,
   for H, phi, +), REFUTED if the sheet gives the shape another value and not this one, and NOT DECIDED if the shape
   is absent. A second value is confirmed if the sheet lists the shape under both letters. Refuted values become
   holes (or are corrected only where the sheet's value reads in every occurrence). Confirmed values become sure,
   with the sheet cited as evidence from outside the letters.
4. Every pair counted is listed with the sheet's record number; the screen is reported even if nothing matches.

## Test B: further letters in the same key (held-out letters)
1. Screen the cipher records of cart. 1598 (and 1597) not already in family E for family E's shapes (bar-and-dot
   signs, infinity, pi, beta, barred p, looped e, reversed c).
2. For a candidate letter: two transcriptions (mine and a blind helper's who has never seen key.json or any decode),
   differences settled on the image, the settled file hashed and stamped BEFORE any decoding.
3. Same-key test (as test/PROTOCOL.md): key.json frozen key only, letter 4-gram score (same model as
   test/transfer_test.py) against 1,000 keys with values shuffled among the shapes; pass = above all 1,000 and above
   the null mean plus half the gap of the R5523 control (-2.51 vs mean -4.55, so null mean + 1.02).
4. Value test on a letter that passes: for each value under test with at least 2 tokens in that letter, score the
   letter with the sign given each of the 20 letters a b c d e f g h i l m n o p q r s t u z and null, every other
   sign at key.json values (first values). The value is SUPPORTED if it ranks first; for a second value, the
   position-specific alternative (h after c-signs for s; etc.) is scored the same way on the tokens where the
   readings use it. A value is promoted to sure only if SUPPORTED on held-out tokens AND each decoded word containing
   it is an Italian word form I can read in context (listed in the report). Otherwise it stays probable or guess.
5. A letter that fails the same-key test is reported as a miss and not used.

## Test C: print and clear copies
ASMi Potenze Estere, Roma, cart. 41-42 online, and printed or calendared editions of the Milanese despatches from
Rome of 1455: any clear copy, minute or period decipherment of R5520, R5535, R5537 or R5541 fixes values directly
(aligned sign by sign). Searched and reported whatever the outcome.

## What is not a test
Internal evidence (a value that makes the four letters read better) keeps a value probable; it is reported
separately as internal.
