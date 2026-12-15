# Result of the de-call blind recheck (6 Dec 2026), against PROTOCOL_DE_v1.0.md (commit a179fdee444, frozen before any crop was cut)

Files: `build.py` (draw, crop cutting, sheets; seeds 20261206 and 20261207), `sheets/` (10 sheets of 8 crops, reference sheets), `ANSWERS_DE.tsv`
(written 2026-12-06T01:21Z, sha256 98b0885e...74bd58, before `IDMAP_DE.tsv` was opened), `IDMAP_DE.tsv` (kind, batch, page, line, site, labels, IIIF URL).
Pool: 120 de-call targets (I, N, P1) and 114 g controls (I, N, G) with a region in the batch's `crops/regions.tsv`; 40 + 40 drawn. The site number
of the batches whose table has no `idx` column is its `tok_index` or occurrence number (a sort key only; no rule change).

| | de | g | x (cannot tell) |
|---|---|---|---|
| 40 targets (the de calls) | 30 | 1 | 9 |
| 40 controls (g on the image) | 8 | 19 | 13 |

By batch, targets: I 19 de / 6 x; P1 6 de / 1 x; N 5 de / 1 g / 2 x. Controls: N 11 g / 8 de / 5 x; G 6 g / 6 x; I 2 g / 2 x.

**Verdict by the rule fixed beforehand: NOT CONFIRMED.** Targets read de 30 of 40 = 75.0% (need 80%, 32); controls read g 19 of 40 = 47.5% (need 85%, 34).
Two things drive it: 13 controls and 9 targets were `x` because the reader's own region left the sign cut by the window or touching its
neighbour (the crop centring is the second-pass reader's call, so a crop with the sign off centre is a defect of the packet, counted as a miss by the rule);
and 8 of the 24 N controls (doubt-confirmed ARW? sites) were read de by this judge, so the judge cannot hold the de/g line on N. The 30 de answers on targets
are not a confirmation of the call: with controls at 8 of 27 readable ones also read de, the shape alone does not separate them in this packet.

Reading: the de call (ARW written by the blind reader for a SIG + SEVEN pair) is **not confirmed** by this recheck and is not refuted either. Words that rest
on it stay as the second passes counted them, and batches I, N and P1 already fail the strict count after the SIGNCHECK, so no class changes.

Limits (all in the protocol): one judge, an AI model of the same family as the readers, no person; crops centred by the reader's regions; no three-judge
verdict; the sign plate of Brice Dudout (pp.188-207) confirmed the same ARW/de confusion on 22 targets and 4 of 4 hidden controls, a different set.

## Rule R4 (MM read as s in batches F and H): shape recheck not run; lexical check only

A shape recheck of R4 needs sure crops of the rounded cursive m and of f/long s to serve as controls; the batch tables hold 6 PI, 4 FL and 38 MM
crops with regions for H, none for sure m, and F's MM rows are line strips without a centred region. No blind packet was built. Instead a lexical check
(not blind to sense, not a shape test): of the 37 H words whose note gives the word R4 produced (`IMAGE_CHECK_H.tsv`), replacing the MM site by s, f, m, n
gives a word of the de, la or en lexicons (`lang/lexicons`) for 34 (s), 15 (f), 8 (m) and 13 (n). It says s is the only value that makes words at most sites; it is
the evidence the rule was built on, not an independent test.
