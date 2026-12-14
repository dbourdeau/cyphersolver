# Protocol eustis1812 H1 (written 2 Dec 2026, before any key value was looked at for this letter)

Written by the orchestrating AI agent (Claude Opus 5.5) on 2 Dec 2026, about 17:05 Eastern. Nobody has checked it.

## Question
Does the Paris legation "1700 = the" code key that we rebuilt from ten letters deciphered at the time (published as
`targets/barlow1812/key.tsv`, merged into dbourdeau/cyphersolver main on 24 Nov 2026 02:25 UTC, commit 59b27b6c39,
sha256 f5207d6f...4e75a, 644 value rows plus a header) predict the period decipherment written above the code numbers
of William Eustis to Joel Barlow, War Department, 25 Sept 1812 (William L. Clements Library, War of 1812 collection,
M-855, Box 2; upstream catalogue entry 770)?

## Why this is a held-out test
The key was fixed and public before this letter was imaged: the Clements order was placed on 25 Nov 2026 and the PDF
arrived on 1 Dec 2026. No value of the key is changed for this test. `key_v1.tsv` is a byte-identical copy of the
upstream file.

## Inputs (all frozen in MANIFEST_v1.sha256)
- `holdout_v1.txt`: the 88 code groups, settled from two blind AI readings (reader A and reader B, Claude Opus 5.5
  helpers, 2 Dec 2026, folders `../readerA`, `../readerB`). The two readers' best readings agree on all 88 numbers.
  Alternatives they noted (1554/1354, 1052/1032, 177/197, 143/1143, 1630/1620) are kept in `settled_groups_v1.tsv`
  and do not enter the score. The orchestrator looked at the doubtful groups on the image and kept the agreed readings.
- `reference_v1.txt`: one token per group, the interlinear gloss written above that group, letters only, lower case,
  exactly as the readers transcribed it (for example `nr` over 1400, `ac` over the first 1223 and `acc` over the
  second). Where the two readers split the gloss differently ("United S." over 256 and 177) both groups are `?` and
  are not counted. The gloss is a period decipherment of unknown hand: it is the reference, not a reading of ours.
- `settled_groups_v1.tsv`: per-group record of both readers' glosses and noted alternatives.
- `score_detail.py`: the per-group listing script (below).

## Metric and decision (fixed here)
- Metric "group" of the upstream tool `tools/holdout/measure.py` (clone of 2 Dec 2026, commit 9c5b6b8b06): share of
  counted groups (86 of 88) whose key value, normalised by `measure.norm`, equals the reference token. A number not
  in the key counts as wrong.
- Pass: score >= 0.85 AND score >= best of 200 shuffled-key controls + 0.30 (seed 18120925).
- Reported as well, from `score_detail.py`: counts of agree / disagree / not_in_key / skipped, and every disagreeing
  group with key value and gloss. A disagreement is a disagreement: no group is re-scored after the run. The listing of
  alternatives is for information only.

## Order of steps
1. Freeze: `freeze.py freeze MANIFEST_v1.sha256` over the protocol (JSON and this file), key, holdout, reference,
   settled groups and `score_detail.py`.
2. Timestamp: only the manifest's SHA-256 goes to FreeTSA (https://freetsa.org/tsr, RFC 3161) as an
   `openssl ts -query -sha256 -cert` request; the reply `MANIFEST_v1.sha256.tsr` is kept here and verified against
   FreeTSA's CA certificate before measuring.
3. Commit the frozen files in a local git repository in this folder (nothing pushed), as `measure.py` requires.
4. Run once: `measure.py PROTOCOL_v1.json`, then `score_detail.py` once. Output kept in `RESULT_v1.json` and
   `detail_v1.txt`. A miss is a result and is reported first.
