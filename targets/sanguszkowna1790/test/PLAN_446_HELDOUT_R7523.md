# Plan: held-out test of the frozen 446 key on the sibling DECODE R7523 (written 11 Dec 2026, before R7523 is transcribed)

Writer: AI agent (Claude Opus 5.5), main agent of catalogue 446. Nothing below has been run.

## Frozen inputs (SHA-256)
- Key: scripts/key_posttest.json 624a8b32b92512ffbd556f1a8eac1ed5e7e09b6bf804c5895209c0de3870765f (unchanged since the
  446 reading; values with '?' count as no value).
- Sign plate v3: plate/PLATE_v3.md 7e671f5c069bdbef7aa76c5e53ef40f6d303092e2f3242693d90517bf791a077,
  plate/plate_v3.json 9e8784fadc50b5b86b5e84d3105e04ce6fb4df11cfeeca00d1470ff4e457fa3e,
  plate/plate_v3.png 3d2aca60e23934ee872831d1b687ae02ad6aa178a8bf572faf6bb569d95f72f8 (made from 446 alone).

## The sibling
DECODE R7523, ANK Archiwum Sanguszków teka 288/5, "Sanguszko Józef" to "Sanguszkowa Barbara", 2 images (I33987,
I33988; copies fetched 11 Dec 2026 by pilot_catalogue, held locally). Polish letter with blocks of signs and, between
the cipher lines, a decipherment of the time in Polish (another hand). Catalogue 444's vetting calls R7523 "a
different symbol cipher, read at the time". Disclosure: before this plan the agent looked once at a 1,300-px overview
of image I33987 to see whether it is a sign cipher (it saw triangles, 3-like and box signs and a few gloss words,
e.g. "wyiazd do cudzych kraiow"); it has not compared any sign with the key.

## Procedure (fixed now)
1. Blind reader (a new helper agent that has never seen the 446 key, reading or this plan's key file): transcribes every
   cipher sign of R7523 with plate v3, line by line, proving it loaded the image (a detail only the image shows);
   signs not on the plate get [n1].. . It does not transcribe the decipherment.
2. The main agent transcribes the decipherment of the time (the clear interlinear text) line by line, as written, and
   pairs each gloss line with the cipher line it stands over. The main agent also transcribes the cipher signs itself
   (second reading), after the helper's file is hashed; differences are settled on the image.
3. Measure, once: decode the BLIND HELPER's transcription with the frozen key (first choice of {A/B}; signs without a
   value and new signs give '?'). For each paired line, normalise decode and gloss (lower case, Polish diacritics
   folded, j->i, everything but a-z dropped). S = 1 - (sum of Levenshtein distances) / (sum over lines of the longer
   length), '?' never matching.
4. Controls: 1,000 keys made by permuting the frozen key's letter values among its valued signs (seed 7523).
5. Pass: S >= 0.60 AND S >= max(controls) + 0.20. Also reported, not part of the pass: S on the settled transcription,
   the share of R7523 signs that are on plate v3, and per-sign agreement of key letter vs gloss letter where aligned.
6. A miss is reported first and means the 446 key does not read R7523 (different alphabet or key); it does not by
   itself refute the 446 reading. No key change before the run; any later change is post-test.
Script: test/heldout_r7523.py (written after this plan, implements 3-5 exactly).
