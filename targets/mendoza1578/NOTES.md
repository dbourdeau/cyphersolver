# Don Bernardino de Mendoza to Alonso de Curiel, London, May to October 1578: four letters in his cipher of signs (BNE MSS/7549)

Status: read. 443 of 467 cipher words (94.9%), each letter over 90%.
Key state: recovered; three signs stand for names and are known from print and sense.

| Letter | BNE MSS/7549 | Words read | Share | State |
|---|---|---|---|---|
| 5 May 1578 | f. 72r, image 78 | 28 of 28 | 100% | read |
| 28 August 1578 | image 127 | 57 of 60 | 95.0% | read |
| 11 October 1578, no day in the letter | f. 132, images 138-139 | 258 of 277 | 93.1% | read |
| 17 October 1578 | image 136 | 100 of 102 | 98.0% | read |

[Viewer](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=138).
Contributed by Carlos Ortega (coforfe), with Claude, in issue #5984. Page shared with [curiel1578](../curiel1578/NOTES.md) and [mendoza1579](../mendoza1579/NOTES.md): `docs/curiel1578.html`.

[Signs](transcription/) · [words](words.txt) · [key](key.tsv) · [names](names.tsv) · [script and count](decode.py) · [key output](decryption/) · [Spanish](reading/) · [English](translation/)

## What they say

Mendoza was the king's ambassador in London, Curiel his contact across the Channel.

- **5 May.** No licence to take saltpetre out of England. He will try with a merchant.
- **28 August.** The bearer, Edmondo Ner[y]le, has a plan about "Fregelongas" that seems thin. La Motte should be warned.
- **11 October.** The queen lets Englishmen cross to Gravelines. Captain "Yoyner" leaves on the 13th with almost 300 men, and Moffet has gone ahead in small groups. Mendoza fears a trick against the fortress.
- **17 October.** Captain Mufete has raised men, after a long talk with the queen. Neither he nor they can be trusted.

## The cipher

One sign for a letter, with three signs for *a*, *e*, *i* and *o*. Two strokes above a sign double it; two below cancel it. Three signs stand for the queen, La Motte and Gravelines. They are holes in the count.

## The text from outside that confirms it

CODOIN 91, pp. 294-295, prints a deciphered letter of Mendoza to the king, London, **11 October 1578** (Simancas, Estado 831 f. 251). It gives the same news in nearly the same words as the long letter without a day:

- the order at Dover for Englishmen with their baggage to cross to "Gravelingas";
- a captain "Joyyes" with almost 300 men and ships at Rochester, who leaves on the 13th;
- "el capitán Moffet había pasado con algunos, era á la desfilada";
- Mendoza has written to Curiel, "con quien tengo cifra", to open his eyes and warn His Highness.

It was found in the review, after the reading. So:

- the key is right;
- the long letter is of 11 October 1578, as the contributor had inferred from the letter of the 17th;
- the sign M is Gravelines, R the queen, W La Motte.

The news of this letter was thus in print. The letter to Curiel was not, as far as we found. Hume's *Calendar* (Simancas ii, no. 534) has the letter to the king in English with "Captain Jones"; seen in search results only. The cipher spells *Yoyner*; the name is not settled.

CODOIN 51, pp. 163-164, prints the clear part of the letter of 5 May and marks the cipher. By its headings it has none of the other three. On pp. 198-199 (22 November 1578) Mendoza says that Curiel's cipher "no es tan copiosa como la que yo envié": two ciphers were in use.

## How it was read

By the contributor's record a search with a model of Spanish made from *Don Quixote* gave the table from the letters of 28 August and 17 October (best -2,161, the next different table -2,559). The letter of May added one sign. The table was closed before the long letter was copied.

**The contributor's programs were not run here.** The review made its own control on the long letter: -2.147 per letter with the table, -3.173 for the best of 500 shuffled tables, and between -2.129 and -1.700 for 100 passages of *Don Quixote*. The letter is a little below the lowest of these passages and far above every shuffle.

The annealer of this repository (`docs/_validate.py`), started from random tables, reaches the same score as the reading (-2.044 per letter, all four letters): the signs alone are enough to find the key.

## Counting

`decode.py` compares signs, key and words: no difference in 70 lines, 1,895 signs. Cut or supplied letters, slips and signs for names make a word a hole. 13, 300 and one *V.m.* stand in clear and are not counted. The contributor counts 446 of 470.

## Names

"Fregelongas" looks like Flushing: CODOIN 91 has "Fregelingas" for it in February 1579. Dobla is Dover, Rrochestre Rochester. Ner[y]le is not identified.

## Transcription doubts

The signs were not compared with the scans in the review: the library's site refused the request. No person has checked signs or reading. The copyist knew the table when copying the long letter.

- letters cut off by the margin in the letter of 11 October - read: completed from the sense, in brackets; checked: image (by the contributor, not in the review), decode; open
- the blotted sign in "Ner[y]le" - read: *y*; checked: image (by the contributor, not in the review), decode; kept as a hole
- "Yoyner", which the print calls "Joyyes" - read: as the signs give it; checked: image (by the contributor, not in the review), decode; open

## Remaining gaps

- letters cut off by the margin - blocker: needs-physical-access
- the signs for the queen, La Motte and Gravelines, known from sense and print only - blocker: no-key-material

## Escalation

- [x] siblings: the four letters read together
- [x] clear-pages: none found in the volume by the contributor
- [x] known-keys: no Curiel key in this repository
- [x] print: CODOIN 51 and 91 searched in the review
- [x] key-rebuild: done from the signs
- [x] retry: done by the contributor

## Credits and licence

Signs, key, readings, translations: Carlos Ortega (coforfe), with Claude; texts CC BY 4.0, code MIT; https://github.com/coforfe/cartas-mendoza-1578. Count, control, printed parallel and `decode.py`: AI agent for the maintainers.
