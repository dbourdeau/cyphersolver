# Protocol: held-out check and reading of DECODE R5505, page 2 (written before any transcription of ours)

Date: 31 December 2026.

## Known before this protocol
- R5505 (ASMi, Carteggio Sforzesco, cart. 1598 no. 31) has two pages in DECODE. Page 1 was tested in PR #5662. This is page 2 (image
  I30570 P2, 24 physical lines, the number 51 in pencil below).
- The project folder targets/brandolini1453 already reads the letter in part: 2,525 of 3,398 letters (74.3 %) on both pages, with a key
  recovered from ciphertext alone. On 31 December 2026 no issue or pull request gives a fuller reading of page 2. Issue #2687
  (Jakub Frackiewicz) corrects one sign of its line 1 ("mi Iacomo da Cesena"); the project took it in.
- The coordinator has seen the page images, #2687 and the reading of page 1, not the project's reading of page 2 beyond the words quoted in
  #2687. He transcribes nothing and arbitrates nothing. The project's file was used only for line numbers and letter counts.

## Fixed inputs
- Key: mesure/key_R5505.tsv, byte for byte the key of page 1 (PR #5662). No value is changed or added.
- Script: the script of page 1 with other line numbers, nothing else.
- Reference: the `read:` lines of the project's third pass (passes/read3_R5505.md), page 2. Only words the project counts as read are
  scored; its unread runs and conjectures are free slots, as wide as twice their letters plus two.
- Images: screen captures 857 px wide, one strip per line, enlarged six times.
- The lesson of page 1: there the brief described the sheet's m badly and the copyists coded it as another sign. Here the shapes were taken again
  from the key sheet itself, and the copyists get two charts of signs cut from the sheet, without any value. The brief describes the sheet's third i
  (code h), its m (code y) and its second o (code t) anew.

## Transcription
Two model copyists, each alone, get the strips, the charts and the brief. A third, equally blind, settles the differences on the image. The
arbitrated file is hashed before the measure and not changed after it. The line-1 sign of #2687 is not pointed out to anyone.

## Measure (one only)
- Held-out portion: physical lines L15 to L24 (last ten lines of the page; L23 and L24 are the bottom groups).
- Spelling made equal on both sides: u = v, i = j, double letters single, the Et sign written e, names spelled out in the table count as one
  unmatched letter.
- Agreement: 1 - edit cost / scored letters of the reference. A free slot takes any one of our letters, or none, at no cost.
- Witnesses: 200 keys with the same values shuffled among the signs (letters and doubles together, words together), seed 5505, scored alike.
- Criterion: agreement >= 0.85 AND >= best witness + 0.30. Both needed. The result is reported as measured, met or not.
- Lines L01 to L14 (--dev) are descriptive only, computed after the held-out measure.

## Reading sheet
After the measure: each word is sure (exact key output that makes a word in place), probable, restored (a sign corrected or supplied by sense,
marked) or unresolved. No text is supplied by a formula. Neither the page nor the letter is called read below 95 % of words.
Readings by Claude models, no human review.
