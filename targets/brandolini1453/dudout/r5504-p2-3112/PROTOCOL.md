# Protocol: held-out check and reading of DECODE R5504, page 2 (written before any transcription of ours)

Date: 31 December 2026.

## Known before this protocol
- R5504 (ASMi, Carteggio Sforzesco, cart. 1598 no. 30): page 1 was checked and reread the same day in our PR #5659 (new folder
  dudout/r5504-3112). Page 2 is an opening: left-hand page (G01-G34) and right-hand page (D01-D21).
- The project folder targets/brandolini1453 already reads the letter in part (60.5 % of the letters on both pages) with a key
  recovered from ciphertext alone. On 31 December 2026 no issue or pull request gives a fuller reading of page 2 (searches:
  R5504, I30567, brandolini1453; series of Mikael Hammarlind: R5422, R5502, R5503, R5506, R5514, R5515, R5517, R5518).
- The coordinator knows the key and the reading of page 1, and has seen a few lines of the project's English summary of page 2.
  He transcribes nothing and arbitrates nothing.

## Fixed inputs
- Key: mesure/key_R5504.tsv, byte for byte the key of page 1. No value is changed or added for the measure.
- Reference: the `read:` lines of the project's third pass (passes/read3_R5504.md), made from another transcription and another
  key. Only words the project counts as read are scored; its unread runs and conjectures are free slots, as wide as twice their
  letters plus two. The right-hand page has more free slots (876) than scored letters (512), so chance agreement is higher
  than on page 1; the shuffled keys measure that.
- Images: screen captures 796 px wide, straightened line by line and enlarged five times.

## Transcription
Two model copyists, each alone, get the line images and a list of sign shapes without values, with four rows of page 1 as a worked
example of the codes. The brief says how y, 9 and h differ, because the copyists of page 1 mixed them up; that note was written by
someone who knows the key, before any copy of page 2. A third, equally blind, settles the differences on the image. The
arbitrated file is hashed before the measure and not changed after it.

## Measure (one only)
- Held-out portion: the whole right-hand page, D01 to D21 (512 scored letters).
- Spelling made equal on both sides: u = v, i = j, double letters single, the Et sign written e, long names one unmatched letter.
- Agreement: 1 - edit cost / scored letters of the reference. A free slot takes any one of our letters, or none, at no cost.
- Witnesses: 200 keys with the same values shuffled among the signs (letters and doubles together, words together), seed 5504.
- Criterion: agreement >= 0.85 AND >= best witness + 0.30. Both needed. The result is reported as measured, met or not.
- The left-hand page (--dev) is descriptive only, computed after the held-out measure.

## Reading sheet
After the measure: each word is sure (exact key output that makes a word in place), probable, restored (a sign corrected or
supplied by sense, marked) or unresolved. No text is supplied by a formula. Holes are marked. The page, or the letter, is not
called read below 95 % of words sure or probable; pages 1 and 2 are counted together at the end. Readings by Claude models, no human review.
