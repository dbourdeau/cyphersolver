# Held-out test protocol: Wellington number-letter letters, 1922 (written 28 Nov 2026, before the measurement)

Written by the main agent (Claude Opus 5.5) on 28 Nov 2026 at about 13:15 EST. Frozen by protocol/MANIFEST.sha256, whose
own SHA-256 is timestamped by FreeTSA (RFC 3161) before either measurement is run.

## What is known before the test
- Three letters, CEHM-Carso Fondo DCXXI: L3 = DCXXI.6.624.1 (slip .0001), L4 = DCXXI.7.647.1 (slip .0001),
  L5 = DCXXI.7.657.2 (slips .0001-.0003). Transcribed blind by two AI agents (T1, T2), settled by a third
  (settle/), all Claude Opus. Hashes: transcriptions_blind.sha256, transcriptions_settled.sha256.
- The main agent has looked at L3's and L5's slips and at all groups' cipher signs. It has NOT opened the slip of L4
  (T1/slip_647.tsv, T2/slip_647.tsv, settle/slip_647_settled.tsv) or the image DCXXI.7.647.1.0001.jpg.
- The key key_v1.tsv was built from L3 and L5 only (scripts/build_key.py, pairing pairs_L3_L5.tsv) before this
  protocol was frozen. Empirical signs come from those pairs; 3 signs (D, 29, 34) are rule fills: R1 letters A-N
  stand for A-N reversed (A=N ... G=H), X and Z swap; R2 numbers 24-37 = A-N in order; R3 0k (k=2..9) = O..V and a
  single digit d (1..8) = V..O. Every empirical sign agrees with the rules.
- Dry runs of the scripts on training data only (L3 against its own slip; four red runs of L5) were made to check the
  code. They are not the test.

## Part A (main test): number-letter key on the held-out letter L4
- Held out: every group of L4 (settle/groups_settled.tsv, ids L4.*) and the whole of L4's slip
  (settle/slip_647_settled.tsv, all lines, image DCXXI.7.647.1.0001).
- Command: `python3 -I scripts/measure.py scripts settle/groups_settled.tsv key_v1.tsv settle/slip_647_settled.tsv L4 DCXXI.7.647.1.0001`
- Score S1: decode L4's groups in order with key_v1 ('?' for an unknown sign) into one string D; join the slip's
  letters (accents dropped, Ñ kept, [x|y] taken as x) into S; S1 = letters in difflib matching blocks / len(D).
- Strict word count: a slip word counts clean only if every letter falls in a matching block. Nothing is supplied.
- Controls: 1000 keys with the same signs and letters permuted at random (seed 20261128).
- Pass rule: S1 >= 0.80 AND S1 above every one of the 1000 controls. Otherwise: fail, reported as such.

## Part B (secondary): red letter runs of L5
- Hypothesis H_red: plain = cipher shifted back 4,3,2,4,3,2,... in the 27-letter alphabet (A-N, Ñ, O-Z), cycle from
  the first letter of each red run, running on through the run. Taken from the four runs L5.26-L5.29 (paired by eye
  with the first four names of slip .0001: Tomás Huerta, Romualdo Flores, Román J. Mendo[z|za], Agustin Quiroz).
- Held out: the other 15 red runs of L5. Their plain text is somewhere in the L5 slips, unpaired.
- Command: `python3 -I scripts/measure_red.py scripts settle/groups_settled.tsv settle/slips_624_657_settled.tsv heldout`
- Score R1: for each held-out run, letters in matching blocks against its best single slip line of L5; summed over
  runs / total letters. Controls: all 19,682 other shift triples, same score.
- Pass rule: R1 >= 0.50 AND R1 above every other triple.

## Rules after measuring
Each part is run once. Changes to the transcriptions, key or scripts after the timestamp are post hoc and are
reported as post hoc, with the frozen result kept.
