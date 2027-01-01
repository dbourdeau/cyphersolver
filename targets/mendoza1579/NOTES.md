# Don Bernardino de Mendoza to Alonso de Curiel, London, May 1578 to March 1579: six letters in his cipher of numbers (BNE MSS/7549)

Status: read in part, open avenues. 486 of 611 cipher words (79.5%); four letters are read, two are read in part.
Key state: recovered; the short names in clear (Gu., Ga., Na. and others) are mostly open.

| Letter | BNE MSS/7549 | Words read | Share | State |
|---|---|---|---|---|
| 27 May 1578 | f. 87, image 92 | 53 of 60 | 88.3% | read |
| 15 January 1579 | f. 154, image 160 | 52 of 53 | 98.1% | read |
| 11 February 1579 | f. 164, images 170-171 | 116 of 129 | 89.9% | read |
| 23 February 1579 | f. 167, images 174-175 | 85 of 113 | 75.2% | read in part |
| 26 February 1579 | f. 170, image 176 | 65 of 83 | 78.3% | read |
| 31 March 1579 | ff. 178-179, images 184-185 | 115 of 173 | 66.5% | read in part |

[Viewer](https://bnedigital.bne.es/bd/es/viewer?id=e4a3e6d1-b6aa-4316-a9c3-5e01ceeb2870&page=92).
Contributed by Carlos Ortega (coforfe), with Claude, in issue #5997. Page shared with [curiel1578](../curiel1578/NOTES.md) and [mendoza1578](../mendoza1578/NOTES.md): `docs/curiel1578.html`.

[Signs](transcription/) · [names of the signs](signs.md) · [words](words.txt) · [key](key.tsv) · [short names](names.tsv) · [script and count](decode.py) · [key output](decryption/) · [Spanish](reading/) · [English](translation/)

The letter of 23 February stands one word above the bar for "read". Four of its verbs are unread and two words need a split made by hand, so it is held at read in part until its lines are looked at again.

## What they say

- **27 May 1578.** Saltpetre and match cord leave England only little by little. Who pays?
- **15 January.** Nothing can be proved against Mufete, but the signs are bad. "Yo no duermo en este particular."
- **11 February.** Secret orders: no supplies to "fo.". Casimir had the queen told that Mendoza was arranging with "fo." to seize him on his way home.
- **23 February.** The same story of Casimir, his money and the queen's ships.
- **26 February.** The man who warned Mendoza died the day before, almost suddenly.
- **31 March.** The English company has been taken from Mufete; advice on the next captain. The middle is mostly unread.

## The cipher

Consonants are the numbers 11 (*b*) to 26 (*z*) in alphabetical order. The vowels and *s* are the figures 2 to 9, each with marked forms. The numbers stand without spaces: a 1 opens a number from 11 to 19, a 2 before 0-6 opens one from 20 to 26. *que* and some short names stay in clear.

26 cannot be told from a 2 with a loop, which is *a*. It is read *z* only where the word asks for it (*hazer*, *dezir*, *hizo*).

## The texts from outside that confirm it

All were found after the reading, in CODOIN 91 (Mendoza's deciphered letters of Simancas, Estado 832).

| Letter to Curiel | In print |
|---|---|
| 11 February: "El qual hizo decir a la Co. que yo tratava con fo. que le tomase a la buelta" | p. 332, to the king, 8 February 1579: "Casimiro hizo decir á la Reina que yo trataba con Mos de la Mota procurase tomarle á su vuelta" |
| 11 February: orders in great secrecy that no victuals leave for "fo."; Englishmen who cross are arrested | p. 341, to the king, 18 February 1579: "Ha mandado juntar asimismo de secreto, que de ninguna manera dejen pasar género de munición ni vituallas á Gravelingas, y que se prendan los ingleses que van á servirle" |
| 26 February, **the letter set aside**: "a sido Dios servido que se muriese ayer, y casi súpito. Quien me advirtió desto… siento mucho por la falta que me ará" | pp. 349-350, to Zayas, 26 February 1579: a man in Walsingham's office, who told Mendoza what passed there, died within two days, "lo cual he sentido en extremo" |

So **Co. is the queen**, and **fo. is La Motte or his post, Gravelines**. `Gu.` writes about saltpetre and match cord, as La Motte does in CODOIN 91, p. 239 (3 June 1578); that is not enough to settle it.

The letter of 27 May has a follow-up in clear: on 4 June 1578 Mendoza asks Curiel "qué cantidad es necesaria, y por qué cuenta se ha d'enviar" (CODOIN 51, pp. 173-174), about the business he wrote of "á los 26".

"Fresingas" is Flushing by the sense.

## CODOIN 51 and these letters

The contributor writes that CODOIN 51 printed these letters with the cipher left blank. By its headings that is not so for all six:

- it prints 15 January 1579 (pp. 204-205, no mention of cipher) and 31 March 1579 (pp. 224-225, "Sigue un párrafo en cifra");
- it prints a letter dated **25** February 1579 (pp. 211-212), with a long paragraph in cipher after news of Casimir. It may be the letter of 23 February; the clear text was not compared;
- no heading was found for 27 May 1578, 11, 23 or 26 February 1579.

The hunt of 22 December 2026 had listed "Mendoza to Curiel, 25 February 1579" as a lead (`research/hunt_2026-12-22/print/README.md`).

## How it was read

By the contributor's record: simulated annealing on five letters, with a model of Spanish made from *Don Quixote*; the table was closed and filed; then the letter of 26 February was copied and read. 74 of 84 words (88.1%) had at most one doubtful number; 1,000 shuffled tables reach 0.336 on a measure where the real text has 0.667. **These tests were read, not repeated.**

The annealer of this repository (`docs/_validate.py`), started from random tables, reaches the score of the reading (-2.303 per letter against -2.314, all six letters): the signs alone are enough to find the key.

## Counting

`decode.py` compares signs, key and words in 104 lines. One line differs (185.28), inside a group that is unread. The contributor counts 491 words. Five of them have a *z* read from 26 by the sense (*hazer*, *haze*, *hizo*, *dezir*, *razón*) and are holes here: 486. Words in clear are not counted. In the letter of 31 March the cut into words is an estimate where the signs give no word.

## Open avenues

1. Look again at the lines with gaps in images 174-175. At 175.5-6 the paper may have "el bellaco hizo dezir luego como llegó aquí a la Co.": the signs copied as *s* may be the 8 that is *e*. CODOIN 91, p. 332, has the same story.
2. A second copy of image 185, made without the reading in view. Two forms of 8, *e* and *s*, look alike there.
3. Compare the clear text of 23 and 26 February with CODOIN 51, pp. 211-212.
4. `Gu.`, `Ga.`, `Na.`, `ra`, `Ci.`, `uo`: other letters of Mendoza of these weeks may name them.

## Transcription doubts

The signs were not compared with the scans in the review: the library's site refused the request. No person has checked signs or reading. There is no blind second copy.

- 26 against the 2 with a loop - read: *a*, or *z* where the word asks for it; checked: image (by the contributor, not in the review), decode; every such *z* is a hole
- the two forms of 8 in images 174, 175 and 185 - read: *e* or *s* as copied; checked: image (by the contributor, not in the review), decode; open, needs a second copy

## Remaining gaps

- 23 February 1579: 28 words, four of them verbs - blocker: workable
- 31 March 1579: 58 words, most in image 185 - blocker: workable
- the short names Gu., Ga., Na., ra, Ci., uo - blocker: open-codes

## Escalation

- [x] siblings: the six letters read together
- [x] clear-pages: none found in the volume by the contributor
- [x] known-keys: no Curiel key in this repository
- [x] print: CODOIN 51 and 91 searched in the review and in the writing-up
- [x] key-rebuild: done from the signs
- [ ] retry: images 174-175 and 185

## Credits and licence

Signs, key, readings, translations: Carlos Ortega (coforfe), with Claude; texts CC BY 4.0, code MIT; https://github.com/coforfe/cartas-mendoza-1579. Count, printed parallels and `decode.py`: AI agent for the maintainers.
