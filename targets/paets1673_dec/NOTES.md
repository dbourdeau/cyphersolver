# paets1673_dec: the States General to Adriaen Paets, 25 December 1673

Draft of the cipher letter that the States General sent to their envoy in Madrid. Nationaal Archief, NL-HaNA 1.01.02 inv. 3932 (minutes of secret resolutions, December 1673), scans 0141 right to 0146 left.

**Already known in clear at the time; no solution is claimed.** The same volume has the resolution of that day, with the same text in clear, on scans 0147 right to 0150 right. This folder gives the transcription, a test of the published key against that clear text, and four code values.

**The key is not ours.** minimumnz published the five letter tables and most codes (`paets1673_feb` to `paets1675_jun`, 7-8 December 2026); Craig Vander Galien added nine code values (`paets1673_1674`). `key.tsv` is his file, unchanged.

## Four code values from the clear resolution

| code | clear resolution | place | in the published key |
|---|---|---|---|
| 220 | Lunenburch | 0145 right, line 17; clear 0150 right | open; Craig Vander Galien had suggested the Dukes of Brunswick-Lüneburg |
| 291 | Denemarcken | the same | absent (292 is *den Coninck van Denemarcken*) |
| 235 | Weenen | 0145 right, line 39; clear 0150 right | absent |
| 403 | voorverhaelde | 0145 left, line 30; clear 0150 left | absent (401 *voors.*, 402 *voorn.*, 404 *gemelte*) |

- Each occurs once here, so each rests on one place in the clear text. All four figures were looked at on the enlarged scan.
- 220 also stands in the letter of 17 January 1674 (`paets1673_1674`, scan 0086L), in "[the King of Denmark, the Elector of Brandenburg] en [220]". The value fits there. That folder is not changed here.

## Test of the published key

- 329 of the 396 cipher words of three or more letters stand letter for letter at the expected place of the clear resolution (326 with the other copy of the clear text).
- Controls: 200 keys with the letters shuffled inside each alphabet give 1.6 on average and 8 at most; all numbers shifted by one give 3 and 0.
- The place is fixed only by the words that both texts have in clear. Most of the 67 others are spelling (*nodige* / noodige), words run together, or slips.
- The frozen rules named a letter-by-letter alignment of the whole text. We used this word test instead, because it is simpler to check. The change was made after the deciphered text had been seen, but before any score was computed.
- The clear resolution had been seen before the rules were frozen, and the four codes had been spotted by eye. They play no part in the test.

## Count

575 cipher words, codes included, after dividing words that the clerk ran together. 543 are given by the numbers and the published key (94.4%). The 32 others:
- 16 slips: a wrong or missing number. For *ge[schieden] [sonder]* (0142 left) the clerk left out the figure 5 that announces the alphabet. *zee* is twice written 31, 13, 3.
- 12 words with a number that one of the readers marked as hard to read.
- the 4 codes above. With them the share is 95.1%, but they come from the clear text, so the cipher counts as read in part (under 95%).

Three plain numerals inside the cipher (900, 49, 20) are not counted.

## Transcription

- Two Claude Opus agents copied the 2,962 numbers from the images, without the key, the clear text or each other's copy. They differ on one number (0144 left, line 2: 13 or 15) and on the place of one marginal addition (0144 left). Both were settled on the image; the number stays marked as doubtful.
- Two other agents copied the clear resolution without seeing the cipher. They differ in abbreviations and in the order of corrections. One ciphered word is concerned: *grypen* (0148 left, line 7), read on the image after the decipherment was known.
- `clear_copy.txt` is copy C with that word. It keeps the struck words, which are often closer to the letter than the corrections.
- Neither pair re-read every line a second time. No person has checked any of this.

## Prior art, 23 December 2026

- F.J.L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den Vrede van Nijmegen* (Utrecht 1892), knew both documents: he cites the secret resolution of 25 December (p. 131, note) and the letter of the same day (p. 135). We found no full text in his book, read by machine text at these places only. He had also compiled the key in 1892, without printing it.
- The register of secret resolutions, 1.01.02 inv. 4575, scans 0457-0460, has the same resolution in clear, seen only as machine-read text.
- This repository, its issues and pull requests: nothing on this letter.
- `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`: no line for 1.01.02 inv. 3932. Line 4069 is 3.01.18 inv. 385, Paets's letters to Gaspar Fagel.
- DECODE, public site: "Paets" gives no record; "3932" gives only an unrelated key at Kew.
- Not checked: HCPortal, Cryptiana for this letter, other nineteenth-century editions, and the letter as Paets received it.

Photographs: Nationaal Archief, public domain. No image is copied here.

## Files

`transcription.txt` (numbers in braces), `decode.py`, `count.py` (writes `decryption.tsv`), `make_reading.py` (writes `reading_nl.md`), `clear_copy.txt`, `translation_en.md`, `verification/` (the four copies, hashes, `check.py`).

## Transcription doubts

- 13 (0144L line 2, *fransche*) - read: 13; checked: image, decode, transcription; the other reader has 15; the tail of a g crosses it
- 26 (0141R line 22, *int*) - read: 26; checked: image, transcription; added between the lines and crossed by a stroke
- 11 (0142L line 20, *maeccen*) - read: 11; checked: image, transcription; written over another number, could be 12

## Remaining gaps

- 16 slips of the clerk - blocker: needs-physical-access; the letter sent to Madrid may have the right numbers; it was not looked for.
