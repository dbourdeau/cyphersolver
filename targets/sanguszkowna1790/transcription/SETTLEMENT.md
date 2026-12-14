# Settlement of transcriptions A and B (catalogue 446), 11 Dec 2026

Reader A: main agent (Claude Opus 5.5), transcription_A_p1_v0.txt (sha256 6e6b9ecb...) and transcription_A_p3_v0.txt
(sha256 39efc56e...; transcription_A_p3_v0fmt.txt restores two missing '.' separators, no sign changed).
Reader B: blind helper agent (Claude Opus 5.5), transcription_B.txt (sha256 db1613b3...), notes notes_B.md.
B saw only the plate and the images; A wrote both files before opening B.
Comparison: scripts/compare_AB.py: 683 of 768 sign positions of A agree with B (88.9%) when B's K is read as A's L
(see 1); {A/B} alternatives count as disagreements. Every difference was looked at on the image by A (working crops, not shipped). A had an informal decipherment guess at the time (disclosed in test/PLAN_446_SOLVE.md); decisions were
taken on the shape seen, not on what decodes better.

## Decisions on the sign inventory
1. Plate K and L are one sign: the lambda with the long stroke from upper right to lower left (B noted the K exemplar's
   "stem" is the side of the preceding triangle). Coded L throughout.
2. B's "tall K" (a tall, usually heavy stroke with a short leg at the foot) is the plate B (tall loop): same ductus,
   loop sometimes closed. Coded B.
3. A tall stroke written just before a hash (Z.3.B.#, B.#, B.Z.L) is a separate sign B, not part of #.
4. [n4] (short u-shape or hooked stroke without a descending tail) is kept apart from U (u with a long tail) and l.
5. [n5] (a curved hook below the line after a sign, three times after L) and the caret above l.3.l.3 are recorded as
   marks [n5] and [^], not as signs.
6. The arch over a stroke marks i (stroke with arch), including arches set above and to the right of the stroke.

## Line-level decisions (A -> settled; B's reading in brackets where it won)
P1 L01 W4 l.s.[n4].l.L.# (B); W7 E.D.L.B.L.E, no J (B); W8 first sign i (B).
P1 L03 W3 D.s.I.Z (A: short stroke, not tall); W7 Z.3.B.# (B); W10 O.P.L.Z.#.O, faint strokes below the last O not signs (B).
P1 L04 W7 D.C.J.i.O.T.{T/[n1]}.s.{l/V}.3 (B, with arch over the I); W8 Z.3.B.# (B); line end is a dash crossed by a
  faint wavy stroke, not Z (B).
P1 L05 W1 8.B.L (B); W7 l.#.B.V.O; W9 B.s.U.S.E.{T/J}.L.8.# (B).
P1 L06 W3 first sign Z with its tail drawn upward ([n3] of B); W4 G.{i/[n2]}.Z.3.B.Z.3; W9 J.L.Z.3.S.O (B); W11 ends s.U.s.U.# (B).
P1 L07 W2 G.D.3 (B: the "4" shape is D, the curl is the flourish of G); W7 E.L.E (A: two dots, open left);
  W11 s.U.G.Q.O.E.J.{3/8}.
P1 L08 W7 O.P.B.s.[n4].l.J.D.3; W8 G.E.s.[n4].l.J.O; W10 Q.B.O.Q.O.G (B); W11 Q.O.s.U.D.3 (B).
P1 L09 W4 E.s.[n4].G.Z.3 (B); W7 ends Z.B.# (B).
P1 L10 W1 one word ...D.3.#.{B/I}.Z.L (B: no word space); W3 E.{E/O}.D.E; W5 ends E.s.[n4].D.{8/3}.
P1 L11 W3 ends L.[n5] (B); W4 Q.O.8.B.s.[n4].Z; W6 P.l.O.B.L.[n5] (B).
P1 L12 W2 last sign {l/i} (L-shape with an arch).
P3 left La: the word after "ich" is the clear "się" or cipher s.U ({<się>/s.U}, left out of all tests); W1 starts with
  the large S (B); W2 s.U.D.{G/8}.L.i; W3 B.#.B.O (B); l.L.P and D.L.P are two words (B); last word ends {L/N}.[n6].
P3 Lb long word Q.s.[n4].B.Z.B.O.l.s.[n4].s.U.P.D (s.[n4] read as one sign H by B: {s.[n4]/H}).
P3 Lc S.8.Z.D.3.G.E.# (B); Z.L.G.l.L | B.D two words (B); G.l.L.B.L.[n5] (B); D.L.B.O (B: one tall loop).
P3 Ld B.B.L.i.B.L.s.U.G.P.3 (B); caret between the 3 and the second l of l.3.l.3 (twice).
P3 Le D.O.Z.3.S.{8/3}.E.
P3 right Ra G.l.{s/l}.B.#; bowtie sign [n9]. Rb begins J.L (B); {8/S}.B.D.3; J.D.G.Z.G.{Z/H}.# one word (B).

## Second look at the merged signs W and H (11 Dec 2026, after the registered tests; asked for before any posting)
v2 writes s+U (u with a long tail) as one sign W and s+[n4] / s+I (s with a short hook) as one sign H. Checked again:
- On the image (5x crops of four W and five H, P1 L02, L05, L06, L08, L09, L11 and the double page): in every W the
  s-stroke runs at the baseline straight into the u; in every H the s-stroke ends in the short upright with a foot,
  the same shape as the free-standing looped-x H of P1 L01 (czasu) and L06 (wyjazdu). No gap wider than inside a sign.
- By distribution, in v1 as both readers wrote it: U occurs 27 times and always right after s (27 of 27); [n4] occurs 9
  times, always after s (9 of 9); s is followed by U 27 times, [n4] 9 times, I once, and by another sign only 3 times
  (all three are doubtful {s/l} readings). The blind helper wrote the same pairs, and read one s+[n4] as H.
Verdict: both merges hold. W and H are two-stroke signs, not pairs of signs.
