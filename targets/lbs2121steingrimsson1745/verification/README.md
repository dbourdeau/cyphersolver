# Checks (28 Dec 2026)

## Blind copies
A second AI agent copied the Lbs 2121 notes blind from the image crops; it saw no reading.
- Files: `blind_l2121_65r_copy.tsv`, `blind_l2121_115v_copy.tsv`, `blind_l2121_sign_inventory.md`.
- They agree with `transcription.tsv` shape for shape, except where `doubts.tsv` lists the blind copy's alternatives: in 65r line B it split M into two strokes and read sign 13 as Z; in 65r line A it has no sign at our row 18 (the staff of the Л before it); on 115v it split K into I + C and allows ᚴ for three ᚠ.
- Lbs 1304 was not copied blind.

## Checking agent (27-28 Dec, for #4594)
An agent that built none of the package recounted every note from the frozen files and recopied 115v blind. Its readings agree. Its corrections were applied then: values fixed only by the name or inside one passage became holes; the image figure follows every listed alternative. 65r A row 18 is not a sign (a capture without the cursor shows it), and 65r A sign 21 is a clear arch-foot staff on that capture.

## After the review of #4594
The count is now in words and is read from the files (`scripts/recount.py`). Recovered values count when two or more different words fix them, as the maintainer proposed; this counts the ring-foot s and the dotted-P g, and leaves the diamond-foot s, the footed L and Λ as holes.

## Recount
An AI agent that built none of the package recounted the words from the files of this folder after the split; its figures are those of `scripts/recount.py` (recorded in the pull request text).

These checks are by agents of the same model family; no person has checked the readings.
