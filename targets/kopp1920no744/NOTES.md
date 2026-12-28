# Berlin to Moscow, SALAMBO dispatch 744, 15 December 1920: Kopp's mission to Lezhava on 15,000 circular saws ordered in Remscheid (catalogue 11235)

Status: in progress. Key recovered (SALAMBO key 76, width 19); read in part: 32 of 70 words as received (45.7%), 37 corrected, 1 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4630; no person has checked the reading.

[Transcription notes](transcription.md) · [ciphertext](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [Russian](reading.md) · [English](translation.md)

## The document

Catalogue 11235. Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 6, [PDF p. 83](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=83) (lower) and [p. 84](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=84): Berlin relay 213 W95, Toruń 5248, Kopp to Chicherin, dispatch 744 of 15 December 1920, indicator 76425 (key 76, 425 letters). One group of five was lost in reception (four spaced marks on p. 83, row 7).

## Key

`key.json`. Single ragged columnar transposition, width 19, 425 cells; columns 0-6 have 23 letters, the others 22. Sending slot of each column, from 0: `0 18 6 12 1 15 9 2 8 16 3 17 10 4 14 11 7 13 5`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in none of the 240 integer lists of width 19, 21 or 25 in the repository's JSON files (review, 28 Dec 2026), and Brice Dudout found it in none of the Kopp, Chicherin, SALAMBO and Lezhava key files.

## How it was found, and controls

Contributor: an annealing solver over column orders (Blood, 30 replicas, Russian four-gram scorer from Wikipedia) on the transcription made without the key found key 76 at width 19 in 15 seconds, +0.151 a letter; 0 of 10,000 random 19-column keys, 0 of 171 swaps and 0 of 342 inserts score as high. After the re-check with the key known the score is +0.658; that figure does not test the changed letters. Not repeated by the review. Review and Brice Dudout: the key applied to the issue's groups gives the issue's output letter for letter.

## Reading

`reading.md` and `translation.md`. In Russian: to Lezhava, an answer to telegram 394/11049: 7,500 circular saws of 38 inches and 7,500 of 40 inches ordered at 770 and 900 marks FOB Stettin, delivery from Christmas to 1 February, the order spread over the largest factories of Remscheid, delayed for lack of money, placed in the hope of the sum soon.

Counting rule (as in kopp1920no745): a word is received (L, or S for a stop) when every letter stands in the transcription; otherwise corrected (R) or unread (U). The x markers (M) are not counted. The contributor's figure of all words read counted the corrected ones.

## Remaining gaps

- 37 corrected words: reconstructions that fit the letters and the sense, many of them one letter off (o/v, c/e, a/o); a reading of these places on the scan, blind to the Russian, may raise the count (workable).
- *z* at the end of the telegram number - blocker: workable; probably a figure or a letter of the reference.
- The lost group (five letters in column 8) - blocker: illegible; no second reception known.

## Escalation

- [ ] siblings: Kopp's other SALAMBO dispatches of 15-16 December in the same file (745 in targets/kopp1920no745 has another key) not searched for a second copy of 744.
- [x] known-keys: the order compared with the repository's key files; no match.
- [ ] print: *Dokumenty vneshnei politiki SSSR* III and Nowak's study of Kopp's reports not checked.
- [ ] retry: blind re-reading of the corrected places on the scan.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, key 76, reading and translation (issue #4630, CC BY 4.0). Brice Dudout: check of the decryption and of duplicates. Daniel Bourdeau: catalogue 11235.
