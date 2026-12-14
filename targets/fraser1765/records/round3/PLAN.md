# Fraser 1765 cipher postscript, round 3: two more blind readers (plan, frozen before the readers start)

17 Nov 2026. AI agents only; no person has checked. This is a transcription round, NOT a test of the key: no pass
or fail mark is set, and nothing here can confirm or refute the key.

## What exists
Four blind readings (SA, SB from the solver; VA, VB from the verifier), aligned unit by unit in
`output/fraser1765_final_2026-11-17/data/four_readings.txt` (140 cipher words, 563 units). Rule then: unit sure
when at least three of four give it unmarked. Result: 77 of 140 words READ (99 by first choices).

## Materials for the new readers
- Line crops: identical in pixels to the verifier's (`crops/lines/`, re-cut here with the verifier's
  `crop_lines.py`, no rotation, native resolution; each line in three pieces plus a reduced overview). Pixel identity
  checked against `output/fraser1765_verify_2026-11-17/crops/lines/` (PNG bytes differ, pixels equal).
- Alphabet sheet version 2 (`sheet/alphabet_sheet2_1.png`, `_2.png`, `sheet/SHEET.md`, boxes `sheet/sheet2_boxes.json`).
  Examples chosen by `scripts/pick_examples.py` from the four earlier readings ONLY: units where all four readers
  give the same letter unmarked; preferring words where no reader marked any letter; one per word; at most 6 for
  o v u e c g q y x and 4 for others; seeded order (20261117); extra rows for word-final o and v; capitals (first
  letters VA or VB wrote as capitals) kept apart. Never the key, the decode, or the sense. Boxes were placed by eye;
  no example was skipped. The worker knows from the earlier notes which places are disputed by sense; the rule above
  decided which places were used, not that knowledge.
- Brief: no key, no language, no subject, no earlier reading or reader.

## Readers
Two fresh agents (Opus, medium effort), launched together, same brief. Each writes only `helpers/readerE.txt` or
`helpers/readerF.txt` (one line per crop id, letters as seen, word breaks, case, punctuation, struck words in braces,
doubtful letters as [x/y] or [?], notes at the end). No file named REPORT.md.

## Six-reader rule (fixed now)
1. The worker aligns E and F to `four_readings.txt` unit by unit into `data/six_readings.txt` (same format, two more
   reader fields), by position only. A reader's doubt = an inline bracket or a note naming that letter. Interlinear
   letters are counted where the earlier file puts them, if a new reader reports them in place or in a note;
   otherwise "-" for that reader.
2. A unit is SURE where at least four of the six give the same first choice and at most one of those four (or more)
   marks it doubtful; otherwise DOUBTFUL with the alternatives.
3. A word is READ only if every unit is sure and the mechanical decode with the frozen key (A-Q B-W C-G D-X E-V F-Y
   H-O I-N K-S L-U M-T P-R) is in that word's existing `accept` field (an English word of the period, a name, or one
   half of a word split across a gap or line; the split halves are listed in the notes). The `accept` field is not
   changed in this round.
4. Report beside the four-reader figures (77 of 140 READ; 99 by first choices): READ count, sure-but-not-word count,
   doubtful count, and the same first-choice count (at least four of six equal first choices, marks ignored).
5. The key is never used to choose between readings.

## Consistency check (not a test)
The verifier's two measures on E and F (its `run_test.py`, copied here as `scripts/consistency_check.py`, its
`wordlist.py` unchanged): share of words E and F give identically that decode to the word list, and the strict share
(no doubt mark from either), with the same 1,000 random paired keys. Reported as a consistency check only; no mark.
