# Le Figaro, 2 F. notice of 1886-05-08 (Cat. 5923)

Status: read in part (3 of 10 cipher words exact in replay, 30.0%; 33/33 units mapped under unchanged frozen Table 47).

## Summary

Cat. 5923 (`18860508-2F.jpg`, SHA-256 `37334d25e1a958a7b5c75603a9fac8de6942e83f3b5a3c4ddb068eb4f36f490e`, BnF Gallica `ark:/12148/cb34355551z/date18860508`) is completely absent from `origin/main` (including `targets/figaro1879table47/comparisons/README.md`) and all GitHub PRs. Applying the frozen `targets/figaro1879table47/key.tsv` table unchanged yields a continuous French rendezvous message:

> **{2F.} [six] [heures] [venez] [prendre] me tram [devant] [au-Bon] par [désespéré]**

## Transcription doubts

- `4b62b` (5923 w8, `anbon`) - read: `[au-Bon]`; checked: image, decode, transcription (`b = n` printed for `9 = u`, referring to *Au Bon [Marché]*).
- `g` (5923 w4, `p`) - read: `[prendre]`; checked: image, decode, transcription (single-letter telegraphic abbreviation before `me tram`).

## Remaining gaps

- too-short: 6 telegraphic abbreviations (`[six]`, `[heures]`, `[venez]`, `[prendre]`, `[devant]`, `[désespéré]`) and 1 single-letter print slip (`anbon` -> `[au-Bon]`), all bracketed as holes.

## Escalation

- [x] print: checked Didier Müller's public BnF Gallica crop `18860508-2F.jpg` sign by sign.
- [x] known-keys: applied frozen `targets/figaro1879table47/key.tsv` unchanged.
- [x] siblings: verified recurring `2F.` rubric and Table 47 abbreviations (`heur`, `deses`) against `targets/figaro1879table47/`.
- [n/a] clear-pages: short newspaper classified notice with no clear companion.
