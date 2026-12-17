# Plan: held-out test of the R7523 key rebuilt from its period decipherment (written 11 Dec 2026, before the run)

Writer: AI agent (Claude Opus 5.5). Target: DECODE R7523, ANK Archiwum Sanguszków teka 288/5, img33987: 13 cipher lines
(C01-C13) with a decipherment of the time written above each line.

## Frozen before this plan (hashes in test/FREEZE_R7523.sha256, which is part of this plan)
- transcription/R7523_settled_v1.txt: blind reader B's signs with B's own blind shape classes of [n2] (closed /
  open / lambda) and Q (digit-9 / centred stem), and one settlement change (C09 token 7 {3/[n3]}).
- transcription/gloss_A.txt: the main agent's reading of the period decipherment, all 13 lines (read from 1x strips).
- key/key_train.json: built by scripts/build_key.py from lines C01-C07 ONLY (alignment of signs with gloss letters).
Disclosures: the main agent has looked at all 13 cipher lines (its own sign-by-sign check of B, C01-C11 at 2x) and at
all 13 gloss lines (to transcribe them), and earlier today aligned B's raw reading with the gloss on C01-C07 only.
No decode of C08-C13 with any R7523 key has been made. The test is blind to the solver, not to the agent.

## Held-out lines: C08-C13 (6 lines)
Measure, once (test/heldout_R7523.py): decode C08-C13 with key_train.json unchanged (signs without a value -> '?');
for each line, normalised gloss (lower case, Polish diacritics folded, letters a-z only) against the decode:
S = 1 - sum(Levenshtein) / sum(max length); '?' never matches.
Controls: 1,000 keys made by permuting the key's letter values among its valued signs (seed 288).
PASS: S >= 0.70 AND S >= max(controls) + 0.30.
Also reported (not part of the pass): gloss words of C08-C13 whose letters are all matched by identical decoded letters
(strict word count), per-line S, and the signs on held-out lines that have no value.
A miss is reported first. Any key change after the run is post-test.
