# Carpi cipher, round 2: frozen protocol (28 Nov 2026, written before the held-out letter is decoded)

Written by the main AI agent (Claude Opus 5.5), 15:45 EST. No person has checked it. The SHA-256 of every file
below is in `MANIFEST_R2.sha256`; only the hash of that manifest goes to FreeTSA.

## Material (HHStA Vienna, RK Maximiliana, AIS images, study use, kept local)
- **Held-out sibling: 29-2-94** (Carpi to Maximilian, 24 June 1513), images 01-05, every cipher line (images 06-08
  have no cipher). Signs: blind transcribers A and B (Opus, 13:51-14:53 EST), every difference (78 rows) settled on
  the image by helper C (Opus, 14:53-15:42 EST). Glosses: C read every gloss line of the letter at 2-3x
  (`HELDOUT_GLOSS_LINES.tsv`, 49 lines). Files: `HELDOUT_29-2-94.tsv`, `HELDOUT_GLOSS_LINES.tsv`.
- **Key letters (glossed siblings other than the held-out one):**
  - 33-2-3 (Jan 1515): the round-1 settled transcription (A, B, C of round 1), unchanged.
  - 29-2-57 (June 1513), images 01-03: round-2 A and B; groups where they agree, plus 180 of 182 differences settled
    by C; 2 unsettled rows left out.
  - 29-3-9 (July 1513), images 04-07: round-2 A and B; only agreed groups and 9 settled rows (37 groups); 165
    unsettled rows left out (C did not reach them).
  - Glosses of the key letters are transcriber A's, placed over groups by A (in 29-3-9 the gloss is a continuous
    line that A split by position).
  - 29-2-50 (May 1513) was not transcribed by anyone in round 2 and is not used.
  - File: `KEY_SOURCE.tsv`. Merge rule in `scripts/merge_r2.py`; code mapping in `scripts/normalize_r2.py`.
- **Target: 34-1-41** (Rome, 31 Aug 1515), fol. 106r, 15 cipher lines: the round-1 settled transcription
  (`../../freeze/SETTLED_TRANSCRIPTION.tsv`, letter 34-1-41), unchanged.

## Key
`scripts/build_key_pair.py KEY_SOURCE.tsv 33-2-3,29-2-57,29-3-9 KEY_R2.tsv KEY_R2_COUNTS.tsv` (round-1 builder
unchanged: hard-EM alignment of glossed chunks; a sign gets its most frequent letter if at least 2 matches and at
least 40% of its matches; codes merged by `decode_test.COLLAPSE`: CX1 -> d, + -> t, s -> o; two adjacent circles = one
token). Nothing from 29-2-94 or 34-1-41 goes in.

## Test (run once)
`scripts/gloss_test.py KEY_R2.tsv HELDOUT_29-2-94.tsv HELDOUT_GLOSS_LINES.tsv 29-2-94 out_heldout/` (docstring is the
rule): character similarity, 2 x LCS / total length, pooled over the 49 glossed lines, between the decoded line and
the held-out letter's own gloss line; control = 1,000 keys with the values shuffled among the keyed signs (seed
20261128). **Pass: real score strictly above the 99th percentile of the 1,000 shuffled scores.** A fail is the result.

## Then the 31 Aug 1515 letter
Decode 34-1-41 with `KEY_R2.tsv`, then re-read all 15 lines. Strict count: a word with any supplied letter is a hole.
Every departure from the key is marked. The faint pencil gloss is not used to fill gaps; where the reading and the
pencil gloss agree or differ is stated.

## Disclosures (what the main agent saw before this freeze)
1. Round 1: the faint later pencil gloss over the first two cipher lines of 34-1-41 was seen (12:43-12:50 EST) and
   read in part; round 1's reading of line 10 was made after seeing it. That reading and its eleven departures are
   known to the main agent.
2. Round 2, 13:49 EST: to check that 29-2-94 is glossed, the main agent looked at one strip of 29-2-94_02 (about 3
   lines) and saw gloss words such as "Veneti", "larga", "Hispani"; at 15:42 EST it printed the first lines of A's, B's
   and C's gloss lines for 29-2-94 while checking files. It has decoded no group of 29-2-94 with any key.
3. Before writing this protocol, the main agent ran the builder once on `KEY_SOURCE.tsv` (15:43 EST; this gives the
   same key the frozen run will give: 27 signs keyed) and ran the scorer in-sample on key letter 29-2-57 with A's own
   glosses to check the pipeline: 0.377 against a shuffled 99th percentile of 0.268. Nothing was changed after it.
4. The code mapping (`normalize_r2.py`) was decided from A's and B's notes before any comparison.
