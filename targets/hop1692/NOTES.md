# Jacob Hop to the Grand Pensionary of Holland, Copenhagen, 15/25 November 1692

Draft in Hop's register of the Danish mission: Nationaal Archief, The Hague, NL-HaNA 1.01.02 (Staten-Generaal) inv. 8636, scans 30 to 37. On three loose sheets (scans 31, 33, 35, 36) the words to be put in cipher are underlined and their numbers written above them.

**Already known in clear; no reading and no solution is claimed.** The clear text is in the draft itself, and N. J. den Tex gave the substance of the letter in print in 1861. This folder adds the key, taken from the draft, and a transcription.

## System

- 24-letter alphabet: a b c d e f g h i k l m n o p q r s t v w x y z (i also for j, v also for u).
- Numbers 25 to 96 are letters, three numbers per letter, 24 apart.
- A number from 1 to 24 is an indicator. It sets the alphabet for all the numbers after it, also in the next words, until the next indicator.
- Letter = place (number - shift) mod 24, with a = 0. `key.tsv` gives the shift of each indicator.
- 21 of the 24 indicators occur, and their 21 shifts are all different. 13, 21 and 23 do not occur. If every shift is used once, theirs are 1, 6 and 9, in an order we do not know; this is an inference.
- No code numbers for words or names occur in this letter.

## Count

`verification/check_key.py` writes `decryption.txt` and prints the figures.

- 121 words, 736 numbers: 707 letters and 29 indicators. 7 letters are not read (a digit or number lost in the gutter or under a blot); 15 numbers have a doubtful digit.
- 107 words agree with the clear words. 690 of the 707 letters stand in order in the clear.
- With the same shifts dealt at random to the indicators (200 times), at most 261 letters do.

**This is a fit, not a test.** The key was taken from these same words, by an agent who had both in view. No part was held out and nothing was registered beforehand. Every enciphered word on these sheets has its clear word, so there is no passage left to try the key on. Indicator 2 rests on a single word.

## The 14 words that differ

- Spelling, or the second transcriber's light normalisation (7): *uytloving*, *deenss*, *tien*, *vyftien*, *ryxd.lers*, *oochmerck*, *nuttighe.t*.
- Slips in the numbers, digits clear on the image (2): 42 (z) for y in *sy*, 33D.04; 55 (q) for r in *personen*, 35D.04.
- Cipher and page differ (2): *aende* over *aen*, 35D.06; *liberaliteyt* without the plural ending, 33D.03.
- Digits not settled (3): *lorrendraeyers*, 33D.09 (57 or 77; 77 gives r); *portien*, 33D.10 (85 or 25; 25 gives i); *diegene*, 35G.07 (a blotted extra number).

## Transcription

- Numbers: read by one agent who knew the clear text and the key. There is no blind second reading of them.
- Clear text: transcribed by a second agent who saw only the images. Where it and the numbers differed, the first agent opened the image again and changed four words: *troepes* (was troupes), *lorrendraeyers* (was correndraegers), *aftegeven* (was "af te gaen", marked doubtful), *groots* (was grooten). The first agent made no full clear copy of its own, so the unenciphered words have been transcribed only once.
- Doubtful words in clear: *soo* 31D.19, *gegeven* 33D.11, *niet* 35G.03 (the sense asks for *met*), *omhalssen* 35G.10.
- Scans 32 and 34 are second photographs of 33 and 35. Scans 30, 31 (left) and 37 hold the rest of the letter in a fair copy without numbers, with a mark to insert sheets 1, 2 and 3; they are not transcribed here.
- No person has checked any of this.

## Prior art, 23 December 2026

- **In print:** N. J. den Tex, *Jacob Hop, gezant der Vereenigde Nederlanden* (Amsterdam 1861), pp. 189-190, <https://dspace.library.uu.nl/handle/1874/297062>. He worked from Hop's registers in the Rijksarchief. He tells in his own words what this letter says: the gifts, the passports, the free shares in the ships, the ten to fifteen thousand rixdollars, the request for more. He also gives Heinsius's cautious answer. In the machine text of the book we found no mention of cipher in connection with this letter, and no key.
- Van der Heim, *Het archief van den raadpensionaris Heinsius*, two volumes on archive.org, machine text: a letter of Robert Goes from Copenhagen of 16 December 1692, none of Hop's from there. The printed correspondence of William III and other source editions were not searched.
- This repository, its issues and pull requests: nothing on inv. 8636.
- `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for 1.01.02 inv. 8636. Line 4074 is NL-HaNA 3.01.18 inv. 272-273, letters of Hop to Gaspar Fagel, one partly in cipher; we have not seen it.
- DECODE, public list: no records for "Jacob Hop" or "Heinsius"; the seven for "Copenhagen" are of 1715 and later. "Hop" alone gives 72 records, of which we looked at the first page. The HCPortal AI register has no record for Hop (checked in the review of #3342). Cryptiana was not checked.
- Same family of cipher in this repository: `wijngaerden1673` (three consecutive numbers per letter, indicators 1 to 24) and `heemskerck1694` (numbers 24 apart, a letter as indicator).

## Open

- The key as sent to The Hague, or the letter as received, would settle indicators 13, 21 and 23. We have not looked for them.
- The other scans of inv. 8636 were searched only through the archive's machine-read text, which showed cipher on scans 31 to 36 alone. We did not look at every image.
- A letter to Hop of 28 November 1687 (inv. 4026, scans 168-169) is in another cipher or key: this one gave nothing on it. That trial was made after the fact, on machine-read numbers.

Images: Nationaal Archief, The Hague, public domain. None is copied here.
