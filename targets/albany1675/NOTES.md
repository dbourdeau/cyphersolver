# "Albany" to Edward Coleman, Rome, 12 January 1675: French in pairs of figures (not in the catalogue)

Status: in progress. Read in part: 25 of 39 cipher words (64.1%). The letters are read; the code numbers are not.

Key and reading by Andrew Sabo with Anthropic Claude (issue #4159, 26 December 2026, text CC BY 4.0, code MIT). Brice Dudout had put the letter on record and tried it without a key (issue #359, 9 November 2026).

## The document

George Treby, *A Collection of Letters and other Writings relating to the Horrid Popish Plot* (London, 1681), part 1, p. 121: "One of the Letters which could not be Decyphered by the Keys found. Rome, January 12. 1675", signed Albany. The letter is printed in English with 13 passages left in figures (315 digits). Under it: "The Cypher which I put into the hands of 300, and that you may have from him, will serve you to Decipher that which is above."
[Page image](https://archive.org/details/bim_early-english-books-1641-1700_a-collection-of-letters-_treby-sir-george-comp_1681/page/n124/mode/1up); [keyed text, EEBO-TCP](https://quod.lib.umich.edu/e/eebo2/A71130.0001.001). By the contributor, p. 25 of the same book has another translation of this letter, with blanks (not opened here).

Edward Coleman, secretary to the Duchess of York, was executed in 1678. "Albany" is taken for the internuncio Ottavio Falconieri: the literature on Treby's papers names Falconieri so, citing M. Hay, *The Jesuits and the Popish Plot* (1934), not seen here.

## The cipher

One pair of figures for one letter; the words are French.

|   | 1 | 2 | 4 | 5 | 6 | 7 | 9 |
|---|---|---|---|---|---|---|---|
| 5 | l |  | f |  | p | h |  |
| 6 | t | r | i/j | q | a | e |  |
| 7 | u |  |  |  | o | c | g |
| 9 | s |  | b |  | d | m | n |

41 stands once, in *bulles*, where l is needed; it has no value in `key.tsv`. The figures 8, 0 and 3 stand only in the stretches without a value.

## How the key was found

By the contributor, from the ciphertext: the first figures are nearly all 5, 6, 7 or 9; the pattern of G04 gives *consantemant*, and its letters give *par le pape* and *l'argant*. The clear English beside it ("with the ... of all", "cannot be put in execution ...") agrees at every passage.

## Checks

- The 315 digits of `transcription.txt` were compared with the page image in the review: they agree.
- `decode.py`: 25 of 39 words whole. The contributor's script gives the same letters: 270 of 315 digits by the key.
- Statistical test (`docs/_validate.py`, model fr-grand-siecle): pass. The reading scores -2.36 per letter; 200 random keys -6.52 on average; a key fitted to shuffled pairs -3.06 at best.
- By the contributor, not run again here: a solver without cribs gave the same running French except c and p exchanged and some rare letters.
- No earlier reading found by the contributor or by a web search in the review. Not read by anyone here: Kenyon 1972, Miller 1973, the body of Miller 1978, Barclay 1999.
- No person has checked the reading.

## 204

204 ends three passages where the sense wants England. The contributor first read it so and then withdrew it: a key of 1675 between the same two men has 289 for England (HMC 13th Report, App. VI, pp. 109-110, by the contributor). It is open here. In a letter of 5 February 1675 (Treby, part 2, p. 7, by the contributor) Coleman says that he could not understand the "new Stile".

## Remaining gaps

- The numbers 204 (three times, after 80, 3 and 81), 8126, 08126, 81272 - blocker: no-key-material; the key left with "300" was not found.
- 6719 after *les cardin* (-aux?) - blocker: no-key-material.
- Slips: 76 for u in *chateau*, 41 in *bulles*, a lost figure in *affaires* and in *credit*, 64 for r in *restablir*, *la* twice, a 7 too many before n - blocker: needs-physical-access; the manuscript was not found online. Treby's papers are now in the Derbyshire Record Office, D239 (contributor).

## Escalation

- [x] siblings: other letters in Treby's two parts and in HMC pp. 49-113 searched by the contributor, mostly in the machine-read text: no other letter with this table
- [x] clear-pages: the English of p. 121 around the passages
- [x] known-keys: the values of 1675 printed by HMC do not include the open numbers (contributor)
- [ ] print: the modern books on Coleman (Kenyon, Miller, Barclay)
- [x] key-rebuild: 19 letters
- [x] retry: a second pass by the contributor fixed no number
