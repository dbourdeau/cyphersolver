# Joint blind k test (Gerlach MS.309, sign OAR): pre-registration v1.0, 6 Dec 2026

Malcolm McBratney (Brisbane), working with Claude (Anthropic). The checks are done with AI tools and no person checks each record by hand.

## Why
The two earlier blind tests of the o-with-pointed-hook sign (OAR) disagree:
- KCHECK (4 Dec, batch O): 21/21 judged k.
- SIGNCHECK (5 Dec, sections F to P4): 13/20 judged k (need 16).

This test puts both sets of disputed crops before the same three new judges in one mixed, re-numbered set.

## Items (101 crops, all already frozen in KCHECK v1.1 and SIGNCHECK v1.0; none recut)
- O: the 21 KCHECK disputed signs (batch O, pp.171-178).
- W: the 20 SIGNCHECK k disputed signs (sections F to P4).
- O-ctl: the 42 KCHECK controls: g 12, k 6, o 6, l 6, h 6, d 6.
- W-ctl: the 18 SIGNCHECK k controls: k 6, g 6, l 6.

Counts: 21 + 20 + 42 + 18 = 101.

Each crop is re-saved as a 300 x 300 greyscale PNG under a new id (seed 20261206). The judges see a new random order and the KCHECK reference sheet (k, g, o, l, h, d from batch L). The id map is sealed until all three answer files are frozen.

## Judges (label-blind; none is told the key, the language, the reading, the question or the subset)
- J1: Claude Fable, effort max, a fresh subagent on the Windows PC.
- J2: Astra, max setting, through Perplexity.
- J3: Gemini, max setting, through Perplexity.

Each judge gets only INSTRUCTIONS.txt, REFERENCE.jpg, ORDER.txt and crops/. Each answer file is frozen (sha256 plus time) and stamped before any scoring.

A judge is re-run only if its file is malformed (not 101 rows, or a letter outside the six). Any re-run is disclosed.

## Scoring (score once; never pooled across subsets)
- Verdict per crop: the letter given by at least 2 of the 3 judges. With no majority, the crop is "no verdict" and counts as not k.
- Gate: at least 25 of the 30 easy O controls (k, o, l, h, d) correct. If the gate fails, the test is void.
- O subset: CONFIRMED if at least 17 of 21 disputed are judged k, and at least 10 of 12 O g-controls are judged g.
- W subset: CONFIRMED if at least 16 of 20 disputed are judged k, and at least 15 of 18 W controls are judged correctly.
- Per-judge figures are reported too, and are not decisive.

## What follows
- Batch O: 801/832 is restored only if BOTH subsets are CONFIRMED. If either one fails, batch O stays at 783/832 = 94.11% (need 791), a fail.
- Sections F to P4: their k words are credited back only if W is CONFIRMED. Even then, P4 (843 + 1 = 844, need 846) and G (809 + 2 = 811, need 815) still fail.
- The result is posted on #1023 and to Dan whichever way it goes.
