# Le Figaro, N. D. J. notice of 1879-06-06 (Cat. 8290)

Status: read in part (4 of 8 cipher words exact in replay, 50.0%; 27/28 units mapped under unchanged frozen D. J. A. table, terminal sign `i` left open).

## Summary

Cat. 8290 (`18790606-NDJ.jpg`, SHA-256 `e3c05e1097e88c2097c68577b315329ee2f81cdf27395d56477079fc64d45966`, BnF Gallica `ark:/12148/cb34355551z/date18790606`) is completely absent from `origin/main` (including `targets/figaro1881dja/comparisons/README.md`). Applying the frozen `targets/figaro1881dja/key.tsv` table unchanged yields:

> **{N. D. J.} Rien. [bien] fou [vous] aimer ainsi [quand] [m'oubliez].**

## Transcription doubts

- `d869251i` (8290 w8, `moubtie?`) - read: `[m'oubliez]`; checked: image, decode, transcription (`2` printed without comma for `2, = l`, and terminal sign `i` left blank in `key.tsv` rather than guessed as `z`/`r`).
- `9`, `1,`, `9,` (8290 w2, w4, w7) - read: `[bien]`, `[vous]`, `[quand]`; checked: image, decode, transcription (standard single-letter abbreviations in the N. D. J. / D. J. A. series).

## Remaining gaps

- too-short: 3 single-letter abbreviations (`[bien]`, `[vous]`, `[quand]`) and 1 word with missing comma + open sign `i` (`[m'oubliez]`), all bracketed as holes.

## Escalation

- [x] print: checked Didier Müller's public BnF Gallica crop `18790606-NDJ.jpg` sign by sign.
- [x] known-keys: applied frozen `targets/figaro1881dja/key.tsv` unchanged, leaving unattested sign `i` blank.
- [x] siblings: compared single-letter abbreviations (`9 = b` for `[bien]`, matching `5565`) against `targets/figaro1881dja/`.
- [n/a] clear-pages: short newspaper classified notice with no clear companion.
