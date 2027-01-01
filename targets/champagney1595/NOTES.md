# Frédéric Perrenot de Champagney to the Constable of Castile, Dole, 29 September 1595 (BNE Mss/776 ff. 138r-139r)

Status: read in part. 30 of 46 cipher words (65.2%).
Key state: partial; 18 letters have a value, three numbers for names and two signs have none.

Madrid, Biblioteca Nacional de España, Mss/776, ff. 138r-139r
([viewer, images 145 and 146](https://bnedigital.bne.es/bd/es/viewer?id=61ef99d1-96a4-44ae-a052-c15e59080d10&page=145)). Original letter signed "F. Granuelle Perrenot", with three passages in cipher. Catalogue 11981.
Contributed by Carlos Ortega (coforfe), with Claude, in issue #5978.

[Signs](transcription.txt) · [words](words.tsv) · [key](key.tsv) · [script and count](decode.py) · [key output](decryption.txt) · [Spanish](reading.md) · [English](translation.md) · [the letter in clear](clear_text.md)

## What it says

Champagney was the brother of Cardinal Granvelle. He warns the Constable, who commands the king's army in Franche-Comté:

1. People suspect preparations "por parte del .0. y aun en la vila de .33.".
2. They talk too freely, "aun sobre la authoridad que puede tener .79. en este país y la gente del".
3. Saltpetre is being collected, and by way of .0. some people profit from it.

The names are numbers between dots and are not known. .79. could be the Constable himself; that is a guess.

## The cipher

One sign for a letter. Vowels have two to four signs, consonants nearly always one. The signs are those of planets and the zodiac, arrows, squares, and letters. The words are kept apart.

## How it was read

By the contributor's record the search used only the 152 signs, the spaces between words and a model of Spanish made from *Don Quixote*:

- the real text scores -479; the best of 20 shuffled texts -856;
- of 20 passages of *Don Quixote* enciphered in the same way, 18 come back with nine letters in ten or more;
- a table from two passages gives the third the same letters for 96, 94 and 90% of its signs.

**These tests were not repeated.** The contributor's programs were read but not run.

The text is short, so the sense carries weight. It fits the clear text on both sides: "ciertas preparaciones que parescen assomar | por parte del .0. y aun en la vila de .33. | segun m'avisan".

## Counting

`decode.py` compares signs, key and words: no difference. 30 words are whole. The contributor counts 32, with "del" and "aprovechan", each of which has a smudged sign. The numbers for names are holes. "en" has a sign seen only once; without it 29 (63.0%).

`docs/_validate.py` passes (-1.737 per letter; the best table fitted to shuffled signs -2.539). Its own annealer does not find the key from so short a text (-2.509).

## What was checked

- The key output gives the reading in every word (`docs/_replay.py`).
- The signs were not compared with the scans: the library's site refused the request of the review. No person has checked signs or reading.
- Not the same: the cipher of Champlitte and the parlement of Dole in the same volume (ff. 43-47), and the alphabet of Champagney and G. du Faing of 1594 (Besançon, Ms Granvelle 65, f. 212v), both by the contributor.
- A web search in the review found Champagney's minutes of 1595 at Besançon and no decipherment of this letter.

## Transcription doubts

- the smudged signs in "del" and "aprovechan" - read: *d* and *i*; checked: image (by the contributor, not in the review), decode; kept as holes
- the first sign of "[u]nos" - read: *q* in the signs, *u* from the sense; checked: image (by the contributor, not in the review), decode; corrected on the page by the writer, open
- a loop in "l?" - read: *o* or *e*; checked: image (by the contributor, not in the review), decode; seen once, open
- the 4 without a cross in "su?ios" - read: *z* from the sense (*suzios*); checked: image (by the contributor, not in the review), decode; seen once, open

## Remaining gaps

- the numbers .0., .33. and .79. - blocker: open-codes
- words cut by the binding or under a blot - blocker: needs-physical-access
- the sign 4 and the vowel in "l?" - blocker: open-codes

## Escalation

- [x] siblings: no other letter in this cipher is known
- [x] clear-pages: none found in the volume by the contributor
- [x] known-keys: two other ciphers of the same circle compared, not the same
- [x] print: the printed inventory says only "parte en cifra"
- [x] key-rebuild: done from the signs
- [x] retry: the signs were copied twice by the contributor

## Credits and licence

Signs, key, reading, translation: Carlos Ortega (coforfe), with Claude; texts CC BY 4.0, code MIT; https://github.com/coforfe/carta-champagney-1595. Count and `decode.py`: AI agent for the maintainers.
