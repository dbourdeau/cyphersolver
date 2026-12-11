# Carpi cipher: frozen protocol (written 28 Nov 2026 before the held-out sibling or the 31 Aug 1515 letter is decoded)

Written by the main AI agent (Claude Opus 5.5). No person has checked it. The SHA-256 of every file below is in
`MANIFEST.sha256`; only the hash of that manifest goes to FreeTSA.

## Material (all HHStA Vienna, RK Maximiliana, AIS images, study use, kept local)
- Key source: Carpi to Maximilian, Jan 1515, **33-2-3** (AIS 4628586), images 04-09: every cipher group, interlinear
  Latin decipherment of the time. Settled transcription `SETTLED_TRANSCRIPTION.tsv` (letter 33-2-3): two blind AI
  transcribers (A, B), differences settled on the image by a third (C); merge rules in `scripts/merge_settled.py`.
- Held-out sibling: Carpi to Maximilian, July 1513, **29-3-9** (AIS 4602070), images 04-07, all glossed cipher lines.
  Transcription: transcriber B alone (`HELDOUT_29-3-9_B.tsv`, B's codes normalized by `scripts/normalize_codes.py`).
  This is single-entry and was read at lower zoom (about 1.3x); A covered only image 04 and C did not settle it.
- Target: Carpi to Maximilian, Rome, 31 Aug 1515, **34-1-41** (AIS 4661947), fol. 106r: 15 cipher lines (the
  transcribers count 15, not 16), settled as above (letter 34-1-41 in `SETTLED_TRANSCRIPTION.tsv`).

## Key (built from 33-2-3 only)
`scripts/build_key_pair.py SETTLED_TRANSCRIPTION.tsv 33-2-3 KEY_FROZEN.tsv KEY_COUNTS.tsv` (docstring has the
rules): codes merged by `COLLAPSE` in `scripts/decode_test.py`; ties fused to the next sign, marks to the sign
before; two adjacent circles read as one token; hard-EM alignment of each glossed chunk to its gloss letters; a sign
gets its most frequent letter if it has at least 2 matches and at least 40% of the sign's matches; one value per sign.

## Test (run once, on 29-3-9)
`scripts/decode_test.py KEY_FROZEN.tsv HELDOUT_29-3-9_B.tsv 29-3-9 . out_heldout/` (docstring is the rule):
- score = share of decoded letters covered when each group's decoded string is cut into words of the fixed lists
  `lex_latin.txt` and `lex_italian.txt` (3+ letters, plus a short list of 2-3 letter words; built by
  `scripts/build_lexicon.py` from four printed texts and a fixed list of period names);
- control = the same score for 1,000 tables with the key's values shuffled among its signs (seed 20261128);
- **pass rule: real score above the 99th percentile of the shuffles and at least 0.30**;
- reported without a pass role: strict word count (groups wholly decoded and one listed word; a group with any
  unkeyed sign is a hole), and exact agreement of decoded groups with the 1513 gloss.
If it fails, that is the result; the reading of 34-1-41 is then still made but marked as resting on a failed test.

## Then the 31 Aug 1515 letter
Decode the settled 34-1-41 groups with `KEY_FROZEN.tsv` (same script, letter 34-1-41), then read it. Every place where
the reading departs from the key (a value supplied for an unkeyed sign, a changed value, a split or joined group) is
marked in the reading file. In the strict count, a word with any supplied letter is a hole.

## What the main agent saw before this freeze (disclosure)
- On fol. 106r of 34-1-41, above the first two cipher lines, there is a faint later gloss (grey, spaced letters,
  probably pencil; hand and date unknown, perhaps a 19th-century archivist). Its words, as far as legible:
  "... ad sententiam ... facere" and "non differt ob eam quam ... causam nec tamen ex animi ... pravitate sed quia".
  The main agent read it at 12:43-12:50 EST and saw, before any key existed, that several sign groups of line 2 fit it
  letter for letter (for example a 7-sign group under "differt"). Nothing from it went into the key builder, which
  reads only 33-2-3. It does mean the "two circles = one letter" token rule was suggested by what the agent saw there
  as well as by the key-builder's lower alignment cost on 33-2-3 (2,397 against 2,485).
- The main agent saw glosses of 33-2-3 image 05 lines 3-4 (key-source letter) and the contact sheets of 29-3-9; it has
  not decoded any 29-3-9 group or any 34-1-41 group with any table.
- The key builder and scorer were developed and checked in-sample on 33-2-3 data only (snapshots of A's transcription),
  where the in-sample check gave 0.376 against a shuffled 99th percentile of 0.290.
