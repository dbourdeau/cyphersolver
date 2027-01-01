# Letter to Colonel Gilbert Talbot at Antwerp, 14 December 1655: "Knows nothing of Maning" (Calendar of the Clarendon State Papers III, no. 212)

Status: read (1 Jan 2027). 2 of 2 cipher words (100.0%) in 1 text are exactly what the key gives; 7 cipher signs. Key state: known: alphabet by S. Tomokiyo, word codes by the editors of the Calendar.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5942](https://github.com/dbourdeau/cyphersolver/issues/5942).

## The text

[*Calendar of the Clarendon State Papers*](https://archive.org/details/calendarofclaren03bodluoft), vol. III, no. 212, pp. 77-78 (leaves n96 and n97). A letter signed "John Vn.", whom the editor tentatively takes for John Thurloe, Cromwell's secretary. It is addressed to "Mons. Burford at Antwerp", the cover name of Colonel Gilbert Talbot. The Calendar prints a summary and leaves the figures as they are.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Clarendon III, no. 212 (`1655-12-14`) | 14 December 1655 (Old Style) | 2 | 2 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The alphabet runs in order from a = 20 to y = 42; i and j, u and v are one letter. Small and high numbers are words: 1 the King, 100 money.

## The man

Henry Manning sold news of the exiled court at Cologne to Cromwell's government. No. 211, printed just before, reports his confession and a rumour of his death. So the writer tells another correspondent that he knows nothing of him.

## The second word

The summary goes on: "the writer cannot send 100 nor any other commodities". The editor explains 100 as money in no. 193. The issue does not list this word; the review added it.

## A letter that answers this one

Thurloe State Papers IV, p. 395: "Burford" writes from Brussels on 16 January 1656, New Style, that "my mother would not be transplanted". That answers the hope in no. 212. His letter has one word in figures, 26 33 39 24 36 31 24 32 38, "gouerment", which S. Tomokiyo has read. It is not counted here.

## Transcription doubts

- none: both pages were compared on the images.

## Verification

- The alphabet applied by script; pp. 70, 77 and 78 of the Calendar and p. 395 of Thurloe IV compared on the page images.
- Not checked: the manuscripts; Carte MS. 213 in the Bodleian, which by the Calendar (p. 413 n.) has the cipher of Talbot and Thurloe.
- `python decode.py --check`: 2 of 2 words, no unmarked difference. `docs/_replay.py talbot1655 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: no. 193 of the same volume and Thurloe IV, p. 395, are in the same cipher.
- [x] clear-pages: the editors' explanations in no. 193 were used.
- [x] known-keys: S. Tomokiyo's table fits.
- [x] print: no reading of the name found by the contributor.
- [n/a] key-rebuild: known key.
- [n/a] retry: nothing is open.
