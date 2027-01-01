# The comte d'Antraigues to Madame Saint-Huberty, Milan, 25 August 1797: two names that Goncourt left in figures

Status: read (1 Jan 2027). 3 of 3 cipher words (100.0%) in 1 text are exactly what the key gives; 16 cipher signs. Key state: known: the cipher of the Prince of Condé, published by S. Tomokiyo.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5920](https://github.com/dbourdeau/cyphersolver/issues/5920).

## The text

E. de Goncourt, [*Madame Saint-Huberty*](https://archive.org/details/madamesainthuber00gonc), pp. 277-281. The comte d'Antraigues, a royalist agent, writes to his wife, the singer Saint-Huberty, on the morning of his flight from Milan. Goncourt prints most of the cipher words with their reading, which is his. Two passages on p. 277 have none.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Goncourt, p. 277 (`1797-08-25`) | 25 August 1797 | 3 | 3 | 0 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

One number for each letter. It is the cipher that the Prince of Condé and his family used from 1792 to 1800. `key.tsv` is S. Tomokiyo's table.

## 22 is k

Goncourt prints "I n s p r u c k" under 7 17 12 16 18 9 3 22. By the key that is *a Inspruk*: the printed letters are shifted by one place. So 22 is *k*, and *c* is 1. The contributor first had 22 = *c* and corrected it himself. The review did not see 22 in Tomokiyo's text; the value rests on Goncourt.

## The names

By the contributor, the Smitmer brothers were bankers in Vienna, and the letter asks for bills on Vienna (not checked). The marquis d'Andreoli, who let him his house in Milan, is named on p. 281.

## Transcription doubts

- none: both passages agree with the page image.

## Verification

- The review decrypted both passages by script and compared p. 277 on the image (leaf n290).
- Not checked: the manuscript, the later studies of d'Antraigues, the Smitmer bank.
- `python decode.py --check`: 3 of 3 words, no unmarked difference. `docs/_replay.py antraigues1797 --check` reproduces.

## Remaining gaps

- none: every cipher word is what the key gives.

## Escalation

- [x] siblings: the letters of the Prince of Condé in the same cipher are on S. Tomokiyo's page.
- [x] clear-pages: Goncourt's readings of the rest of the letter were used.
- [x] known-keys: the published table fits.
- [x] print: the later studies of d'Antraigues were not searched.
- [n/a] key-rebuild: known key.
- [n/a] retry: nothing is open.
