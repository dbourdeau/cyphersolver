# Protocol: held-out check and reading of DECODE R5504, page 1 (written before any transcription of ours)

Date: 31 December 2026.

## Known before this protocol
- R5504 (ASMi, Carteggio Sforzesco, cart. 1598 no. 30) has two pages in DECODE. We hold page 1 only (34 physical lines).
- The project folder targets/brandolini1453 already reads it in part: 2,724 of 4,504 letters (60.5 %) on both pages, with a key
  recovered from ciphertext alone. On 31 December 2026, 13:16 UTC, no issue or pull request gives a fuller reading of R5504
  (the series of Mikael Hammarlind covers R5422, R5502, R5503, R5506, R5514, R5515, R5517, R5518).
- The coordinator has seen the project's reading, so he transcribes nothing and arbitrates nothing.

## Fixed inputs
- Key: mesure/key_R5504.tsv = the table published in #5622, #5625, #5633, #5648 (used for R5506), the rows Rex and Qui of #5652,
  and 19 entries that we read ourselves on the sheet "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853, P58, right page)
  and that the published table lacks: gg, mm, dd, bb, Vo, si, qua, que, pax, conducta, treuga, Federicus de Urbino, Florentia,
  gentes regis Aragonum, gentes dominii Venetorum, Ferraria, and one name we could not read. No value is changed or added later.
- Reference: the `read:` lines of the project's third pass (passes/read3_R5504.md). It was made from another transcription and
  another key (recovered without the sheet), so signs and key are both tested. Only words the project counts as read are scored;
  its unread runs and conjectures are free slots, as wide as twice their letters plus two.
- Images: screen captures 857 px wide, enlarged four times.

## Transcription
Two model copyists, each alone, get the strips and a list of sign shapes without values. A third, equally blind, settles the
differences on the image. The arbitrated file is hashed before the measure and not changed after it.

## Measure (one only)
- Held-out portion: physical lines L25 to L34 (last ten lines of the page; L28 is clear text; 357 scored letters).
- Spelling made equal on both sides: u = v, i = j, double letters single, the Et sign written e, names spelled out in the table count as one unmatched letter.
- Agreement: 1 - edit cost / scored letters of the reference. A free slot takes any one of our letters, or none, at no cost.
- Witnesses: 200 keys with the same values shuffled among the signs (letters and doubles together, words together), seed 5504,
  scored in the same way.
- Criterion: agreement >= 0.85 AND >= best witness + 0.30. Both needed. The result is reported as measured, met or not.
- Lines L01 to L24 (--dev) are descriptive only, computed after the held-out measure.

## Reading sheet
After the measure: each word is sure (exact key output that makes a word in place), probable, restored (a sign corrected or
supplied by sense, marked) or unresolved. No text is supplied by a formula. The page is not called read below 95 % of words by sense.
Readings by Claude models, no human review.
