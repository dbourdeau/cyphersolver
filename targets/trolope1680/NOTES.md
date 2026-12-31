# trolope1680: Diego Trolope, La Laguna, to his agent Gerónimo Pérez Trigo in Madrid, 27 December 1680 and 9 January 1681

Status: **read**
Key state: recovered
Method: key recovered from ciphertext-only.

Catalogue: 1606. The library calls the writer "Crolope"; he signs Trolope, and the cipher has Trolope too. Two letters in cipher on two pages, with a postscript of 12 January 1681 in clear; page 4 is blank. [Library viewer](https://bnedigital.bne.es/bd/es/viewer?id=8b0f5fc5-5240-4104-8392-76cf341135c4). The catalogue had "12 Jan 1681" and no shelfmark or place.

- Page 2, first letter, Biblioteca Nacional de España, MSS/20210/46, viewer page 2: 804 of 811 cipher words, read
- Page 3, end of the first letter and second letter, Biblioteca Nacional de España, MSS/20210/46, viewer page 3: 892 of 906 cipher words, read

1696 of 1717 cipher words (98.8%), 7293 signs. Numbers count as words. A word with a letter left out or mistaken by the writer is a hole where the sense calls for another letter; spellings of the time are not.

## The key

`key.tsv`. Eleven pairs of letters, each used both ways, and five pairs of digits. A sign like a 3 is y. Abbreviations are enciphered as they stand (jnf = vmd, q^e = pa).

## The letters

The writer, once a farmer of the royal customs of the Canaries, writes to his agent at court. The first letter says "don Gerónimo Pérez Trigo is Diego Trolope in Madrid": the agent stands for him there. The new captain general, Félix de Silva, has had the customs seized for them, and "it will be necessary to give him gloves". On New Year's day the council of the island chose a collector for La Orotava: 14 votes against 14, and the corregidor decided for the friend. Who Trolope was is not known.

## Two versions of the text

The file `resultados/lectura_literal` in the contributor's repository differs from the text in the issue. The text of the issue is used here; it is the one that the transcription gives.

## Checked in the review (31 December 2026)

A separate decoder on the transcription gives the text printed in the issue letter for letter. The exchange of digits fits every number. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the images of the library, and the postscript in clear against the page. The solver runs were not repeated. No person has checked the signs or the reading.

## Transcription doubts

- i and u - read: by the sense; checked: image (contributor), decode; evidence: the strokes often have no dot
- *echara* (page 2, blotted), *besamos* (page 3, written over), *rentas* (page 3, one sign not seen) - read: as holes; checked: image (contributor), decode
- *punto* and *se hora* (page 3) - read: *punto* as a hole; checked: image (contributor), decode; evidence: strange in the sentence

## Remaining gaps

- 21 words with a slip or a doubt - blocker: illegible; slips of the writer and three damaged places

## Escalation

- [x] siblings: page 4 is blank; no other letter of the writer was looked for
- [x] clear-pages: the postscript of 12 January
- [n/a] known-keys: the key came from the letter
- [n/a] print: no reading found in the repository or the catalogue; no search in print is reported
- [x] key-rebuild: all letters and digits
- [x] retry: every sign was put through the key again in the review

## Credit

Carlos Ortega (coforfe), with an AI agent: transcription, key, reading and translation. Issue [#5673](https://github.com/dbourdeau/cyphersolver/issues/5673). The lead came from this project's sweep of the library's catalogue (research/chrome_pass_2026-11).
