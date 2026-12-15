# Settler (reader C), round 3: rules used and doubts

Start: Sat 5 Dec 2026 11:25:40 EST (from `date`). End: Sat 5 Dec 2026 11:39:17 EST (from `date`, see last line).
Read only: BRIEF_settler.md, SIGN_CHART_R3.md, SIGN_CHART_R3_v2_REVISION.md, cmp/GROUPS_AB.tsv and the image
34-1-41_01_full.jpg. Shapes only; nothing decoded.

Tools in this folder: `crop.py`, `z.py` (contrast crop), `tile.py` (several zoomed boxes in one sheet), `bar2.py`
(prints the ink of one sign as text, threshold 135 on a 0-255 grey scale; paper is about 160, ink under 100). With
`bar2.py` I measured how far a cross-bar reaches left and right of the upright. `work_notes.txt` is the running log.
Note: the baselines in the brief sit about 10-20 px above the real ink on lines 10-23; crops were widened.

## Family 1: circle with a stroke from its top (SA, s, o n, n)
What I saw, at 6-8x:
- **SA** (reference places, line/x of the sign): 11/1900 and 11/1965 (both in group x 1898), 10/1300, 10/2120,
  11/770, 13/1000, 14/740, 19/1965, 15/2140. The circle's outline runs on over its top into one arch that comes down
  to the line or well below it. The arch has no separate left leg. Usually the tail ends below the line.
- **o n** (only two places on the page): 11/1330 and 17/960. The circle is closed and the n is a true n: its own left
  downstroke, two legs, ending on the line. At 11/1330 the n touches the circle at the top, but its left leg is a
  separate downstroke, so it stays `o n`.
- **s**: 20/1255 (short free flick at the top right that stays above the circle, followed by a separate n) and,
  less sure, 14/1190 (the stroke rises a little higher; I chose s over CX1).
- **n** alone (no circle): 19/2030, 20/770.
- Difference from CX1: CX1 (agreed places, e.g. 9/2510, 20/1545) has an ascender that rises and hooks right and
  stays up. An SA arch comes back down to the line. 19/1110 is a tall SA whose arch rises higher than usual but still
  lands on the line (CX1 possible).

## Family 2: crosses and uprights with a bar (Y2, +, t, Y1)
The pen makes a thick upright (5-6 px) with the bar starting at it. At 2-4x, the upright's own width looks like a
short left half of the bar, so these signs look like t or + until measured. Pixel measurements:
- **Y2** (bar 0-2 px left of the upright, 9-13 px right): 9/2455, 16/1740, 16/2030, 17/1121, 17/1185, 17/2020,
  18/2430, 19/1030, 19/1530, 20/1765, 20/1935, 21/1540, 22/2115, 22/2205, 22/2480, 23/1115, 11/1660 (top flagged
  to the right, still nothing on the left). Several have a slightly hooked or flagged top; v2 allows that for Y2.
- **+** (bar clearly crosses): 9/2547 (8 px left / 9 right), 13/2335 (~15 left), 17/1780 (~16 left, bar runs into
  the arch of the SA before it), plus the clear `+ o` signs seen by eye at 10/2335, 11/830, 11/1165, 14/690, 14/790,
  19/1475, 21/1935. Borderline: 20/1485 (5 px left, 10 right: exactly half, top plain, so + by the rule; Y2 is close).
- **t**: I found no sign with a clearly hooked top AND a bar reaching left. Every t of the readers I checked was a
  Y2 by measurement. Count 0.
- **Y1** (two arms right, none left): 10/700 (both readers had t; two arms right with a foot curling left), 21/1710,
  22/880, 22/1135, 15/1060, 15/1390, 15/1600, 17/1375, 17/1955, 20/705, 20/1665, 23/1770. Doubtful: 11/1435 (arms
  at the middle and near the bottom, the low one curving; it could be a Y2 with a foot), 16/2600 (blotted, Y1?).

## Counts on the settled page (cipher groups only, Latin excluded)
SA 42; `o n` 2; s 2; n without circle 5 (2 of them in `o n`, 1 after s); Y2 40; + 14; t 0; Y1 28 (+1 `Y1?`).
164 groups: 83 were DIFF rows (86 in GROUPS_AB minus 3 merged into neighbours), 1 agreed row re-coded by v2
(11/1631: t to Y2), 80 agreed rows left as they were. No agreed `o n`, `n`, `s` or `+` changed on checking.
`conf` h on agreed rows means "both readers agree and the v2 signs were checked", not that I re-read every sign.

## Places I am unsure about
- 11/1158: cross at x~1435 coded Y1 (two right arms); Y2 if the low arm is only a foot into the d. conf l.
- 14/962: `z w o o a`. The two circles are linked by a stroke along their tops; could be OO, or s + o.
- 14/1153: `s` vs CX1 for the third sign.
- 18/1631: last sign `z?`: zigzag like z but the right part is a heavy oblique stroke; loop not visible. B's X1.
- 18/1880: tall sign coded b; its top is heart-shaped with a notch and could be read open (BO).
- 18/2022: tall sign coded BO (top curls over and ends free).
- 19/1456: the z at x~1700 is 11 px after Q and 17 px before the 7. I joined it to the group (reading 2 had it
  as a separate X2 group). Same doubt for 22/553 (final z joined) and 9/1770 (`2 5` kept apart from `q/ d D Y1`).
- 19/967: SA with a tall arch; CX1 possible.
- 20/1427: + vs Y2 exactly on the half-way line.
- 20/1849: last sign X1 (new code): a filled triangular, Delta-like body with a tall stem rising from it, the top
  bending slightly left. It may be a heavily inked d.
- 20/2087: only two circles between the two w (reading 1 had three).
- 23/2131: a short stroke from the SA runs into the E. I read it as E's lead-in, not a tie `-`.
- 10/691: both readers had t for the first sign; it has two right arms and no left bar, so Y1.
- 17/2216: first sign K2 (closed loop above a single bar), reading 1 had K2, reading 2 K1.
- 17/936: first sign g (script g), not q.

End time from `date`: Sat Dec  5 11:39:17 EST 2026
