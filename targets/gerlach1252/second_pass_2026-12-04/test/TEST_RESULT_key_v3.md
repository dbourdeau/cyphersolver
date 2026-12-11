# key_v3 on the ten held-out pages (second pass; 4 Dec 2026)

Pages drawn before the build (seed 20261204, FREEZE_testlist.txt): pp.21 (D), 30, 32 (E), 43, 47 (F), 76 (H), 93, 98 (J), 172, 176 (O).
Decoded with the frozen key_v3 (key_v3/FREEZE_key_v3.txt, 2026-12-03T14:29:44Z) and with plain key_v2 from the same BLIND.tsv rows
(scripts/test_v3.py). Every sign whose letter changed is listed in test10_changes.tsv (auto class) and test10_final.tsv (final class;
two overrides with reasons in test10_overrides.tsv).

How a change is classed: against the first-pass judge's verdict as carried in the batch reading's correction notes. "Fixed" = the
v2 word was a judged slip and the changed sign now gives the reading's intended letter (u/v taken as one letter; 4 signs in words
with a second, unchanged slip are counted, the other slip is not). "Broken" = the v2 word was judged sense and v3 changes it.
This is a mechanical comparison with the existing judge, not a fresh blind judge. Units are decoded letters (the judges' unit);
a broken R2 sign turns one S letter into two wrong letters, so units rise by 1 for each.

| Page | Batch | Before: S / units (first pass of record) | Signs fixed | Signs broken | After: S / units | Share before -> after |
|---|---|---|---|---|---|---|
| p.21 | D | 460/476 | 8 | 0 | 460+8-0 = 468/476+0 = 468/476 | 96.6% -> 98.3% |
| p.30 | E | 450/455 | 0 | 0 | 450+0-0 = 450/455+0 = 450/455 | 98.9% -> 98.9% |
| p.32 | E | 442/456 | 0 | 0 | 442+0-0 = 442/456+0 = 442/456 | 96.9% -> 96.9% |
| p.43 | F | 454/503 | 33 | 0 | 454+33-0 = 487/503+0 = 487/503 | 90.3% -> 96.8% |
| p.47 | F | 146/155 | 8 | 0 | 146+8-0 = 154/155+0 = 154/155 | 94.2% -> 99.4% |
| p.76 | H | 510/527 | 7 | 0 | 510+7-0 = 517/527+0 = 517/527 | 96.8% -> 98.1% |
| p.93 | J | 504/508 | 0 | 0 | 504+0-0 = 504/508+0 = 504/508 | 99.2% -> 99.2% |
| p.98 | J | 750/763 | 0 | 2 | 750+0-2 = 748/763+2 = 748/765 | 98.3% -> 97.8% |
| p.172 | O | 390/398 | 0 | 0 | 390+0-0 = 390/398+0 = 390/398 | 98.0% -> 98.0% |
| p.176 | O | 443/458 | 0 | 1 | 443+0-1 = 442/458+1 = 442/459 | 96.7% -> 96.3% |
| All 10 | | 4549/4699 | 56 | 3 | 4602/4702 | 96.81% -> 97.87% |

All: 4,549 + 56 - 3 = 4,602; units 4,699 + 3 = 4,702; 4,602 / 4,702 = 97.87% (was 4,549 / 4,699 = 96.81%). Net +53 signs.
Not counted either way: 2 signs on p.43 L01 ('farft' -> 'faust'), which the F judge scored N and which stay without clear sense.

By rule (attributed by line): R1 (QQ not before u = w) 8 fixed, 0 broken; R3 + R4 (batch F reader: 4R = u, MM = s; H: MM = s)
48 fixed, 0 broken; R2 (ARW before n/m = de) 0 fixed, **3 broken** (p.98 'dignis', p.98 'besserung mag', p.176 'gmachten'
across a line end); R5 (batch N) not tested: no N page was drawn.

Verdict: R1, R3 and R4 pass on fresh pages. **R2 fails** (no gain, three new errors: Latin 'gn' and an n/m sign after g
across a missing divider or line end). key_v3 stays frozen as it is; a key_v3.1 without R2 is declared and frozen before batch L
is decoded (key_v3/FREEZE_key_v3_1.txt).
