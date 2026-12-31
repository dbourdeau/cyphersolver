# Protocol: held-out check and reading of DECODE R5505, page 1 (written before any transcription of ours)

Date: 31 December 2026.

## Known before this protocol
- R5505 (ASMi, Carteggio Sforzesco, cart. 1598 no. 31) has two pages in DECODE. We hold page 1 only (38 physical lines).
- The project folder targets/brandolini1453 already reads it in part: 2,525 of 3,398 letters (74.3 %) on both pages, with a key
  recovered from ciphertext alone. On 31 December 2026 no issue or pull request gives a fuller reading of R5505. Issue #2687
  (Jakub Frackiewicz) concerns page 2, which we do not hold.
- The other letters of the series were read with the period key sheet by Mikael Hammarlind (#5622 to #5652).
- The coordinator has seen the project's reading of this page, so he transcribes nothing and arbitrates nothing.

## Fixed inputs
- Key: mesure/key_R5505.tsv = the tables published in #5622, #5625, #5633, #5636, #5648 and #5652, and 17 entries of the sheet
  "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853, P58, right page) that these tables lack: gg, mm, dd, bb, Vo, si, qua,
  que, pax, conducta, treuga, Federicus de Urbino, Florentia, gentes regis Aragonum, gentes dominii Venetorum, Ferraria, and one
  name we could not read. The 17 were first copied from the sheet for R5504 and checked again on the sheet here. No value is
  changed or added later.
- Reference: the `read:` lines of the project's third pass (passes/read3_R5505.md). It was made from another transcription and
  another key (recovered without the sheet), so signs and key are both tested. Only words the project counts as read are scored;
  its unread runs and conjectures are free slots, as wide as twice their letters plus two.
- Images: screen captures 857 px wide, enlarged four times.

## Transcription
Two model copyists, each alone, get the strips and a list of sign shapes without values. A third, equally blind, settles the
differences on the image. The arbitrated file is hashed before the measure and not changed after it.

## Measure (one only)
- Held-out portion: physical lines L29 to L38 (last ten lines of the page; 454 scored letters).
- Spelling made equal on both sides: u = v, i = j, double letters single, the Et sign written e, names spelled out in the table count as one unmatched letter.
- Agreement: 1 - edit cost / scored letters of the reference. A free slot takes any one of our letters, or none, at no cost.
- Witnesses: 200 keys with the same values shuffled among the signs (letters and doubles together, words together), seed 5505,
  scored in the same way.
- Criterion: agreement >= 0.85 AND >= best witness + 0.30. Both needed. The result is reported as measured, met or not.
- Lines L01 to L28 (--dev) are descriptive only, computed after the held-out measure.

## Reading sheet
After the measure: each word is sure (exact key output that makes a word in place), probable, restored (a sign corrected or
supplied by sense, marked) or unresolved. No text is supplied by a formula. The page is not called read below 95 % of words by sense.
Readings by Claude models, no human review.
