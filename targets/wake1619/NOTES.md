# Sir Isaac Wake to the Secretary of State, Turin, 27 September 1619: nine words left in figures in Cabala

Status: read (1 Jan 2027). 9 of 9 cipher words (100.0%) in 1 text are exactly what the key gives; 57 cipher signs. Key state: known: S. Tomokiyo, Cryptiana. `key.tsv` has the values used here.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5957](https://github.com/dbourdeau/cyphersolver/issues/5957).

## The text

[*Cabala, sive Scrinia Sacra*](https://archive.org/details/cabalasivescrini00londiala) (1654), pp. 180-182 (leaves n205 to n207). Wake was the English agent in Turin. The editor explains the codes of a number and a letter in the margin, for example 52.c, the Duke of Savoy; those readings are his. Nine spelled words stay in figures.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Cabala (1654), pp. 180-182 (`1619-09-27`) | 27 September 1619 | 9 | 9 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The numbers run with the alphabet: a is 1 to 5, b 6 and 7, c 8 and 9, and so on.

## What it says

Wake reports a secret payment of the Duke of Savoy to Count Ernest of Mansfeld, and that it was being hidden from "the Agent of England": from himself. Earlier in the letter the envoys hope that the Duke of Saxony will join in the election of the King of the Romans.

## Monny

33 39 34 35 61 gives *monny*, with *n* (35) where *money* would want an *e*. It may be the spelling of Wake or a misprint for 15. Every number has its value, so it is no hole.

## Transcription doubts

- all nine words - read: as the contributor gives them; checked: machine text of the scan, decode; the page images did not open for the review.

## Verification

- S. Tomokiyo's table applied by script: nine words of nine. The numbers agree with the machine text of pp. 180-182.
- Not checked: the page images, the original in the State Papers (which may have a decipherment), the editions of 1663 and 1691, Gardiner (1868).
- `python decode.py --check`: 9 of 9 words, no unmarked difference. `docs/_replay.py wake1619 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: other letters of Wake in this cipher are on S. Tomokiyo's page.
- [x] clear-pages: the editor's notes in the margin were used for the persons.
- [x] known-keys: the published table fits.
- [x] print: the contributor looked at the editions of 1663 and 1691 and at Gardiner (1868): no reading.
- [n/a] key-rebuild: known key.
- [n/a] retry: nothing is open.
