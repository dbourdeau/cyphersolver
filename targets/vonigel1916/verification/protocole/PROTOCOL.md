# Protocol, von Igel code 1916 (written 23 December 2026, before measure.py was run)
Not blind: the passages without clear (192/16 from "Unter den Umständen", 215/16 from "dass das" on) had ALREADY been read by sight
with the key by the same agent. This protocol therefore cannot test the reading. It tests only the key and the common dictionary.
Inputs frozen: scripts/data.py (transcription, pairs, inferred values), codelib.py, measure.py; hashes in MANIFEST.sha256.
One run, seed 192, 1000 witnesses each.
- C1, positive control: every piece with a clear held out in turn, key from the other pieces. Pass: agreement >= 0.95 of covered groups and above every witness.
  Limit: groups and clear words were aligned by the same agent, who saw all the pieces.
- M1: share of groups without clear that obey the page rule. Pass: >= 0.95 and above every witness.
- M2: share of groups without clear whose serial is in the key from period clears only. Pass: >= 0.50 and at least 0.25 above the best witness.
The values proposed for groups with no clear anywhere (INFERRED) are not tested by any of these; they stay "probable" at most.
Whatever comes out is reported. No second run after a change of data.
