# The letters of 20 and 23 February 1673 counted with the clear words beside the numbers (31 December 2026)

By the answer to #4889 a word that is written over the cipher counts as read. Andrew Beling transcribed both letters with the clear word of the time beside each number group (`../addition_2026-12-26/`). This is a recount of that work. The numbers, the key and the reading are unchanged.

| Letter | Cipher words | Key alone | Key or clear word | Bar (95 %) |
|---|---:|---:|---:|---:|
| 20 February 1673 | 206 | 161 (78.2 %) | **205 (99.5 %)** | 196 |
| 23 February 1673 | 85 | 37 (43.5 %) | **85 (100 %)** | 81 |

"Key alone" is the letter rule and the word codes known before each letter, as in `../addition_2026-12-26/count_output.txt`.

- **What the clear words add.** 86 are code words (40 and 46). Six are letter words with one letter missing, wrong or lost in the binding: *verkeertelyck, gedirigeert, boven, vertrouwt* (20 February), *gereduiseert, Bornonville* (23 February).
- **Still open (1).** *heeft*, 20 February: the numbers give *heet*, another word.
- **On the scans.** We opened 670 right, 671, 686 right, 687 left and 688 right. The clear words of all 92 places stand there beside their numbers and are easy to read. We did not compare every number again.
- **What the sheets are.** The volume seems to be the sender's own book: the left side of scan 670 is a draft with many corrections. The two letters are in a neat hand. In the letter of 20 February the clear text stands below the lines of numbers. In that of 23 February the letter is in clear, and the numbers stand above the underlined words. So the clear words are most likely the sender's own text, not a decipherment by the receiver.
- **One sense, two forms.** Four codes have the clear word in two forms: 160 *Schwerin / Baron van Schwerin*, 173 *Staete gnall / de Staets gnal*, 391 *Armee / Armeen*, 697 *stilstant / stilstandt van waepenen*. They are counted.
- **Not counted.** The letter of 4 October 1672 is a draft; whether a draft counts is an open question under #4889. The clear text of 13 October 1672 is a draft on another scan. Both keep their count by the key alone.

`RULE.md` (SHA-256 `6811be265efc6c1537bfef68564a72c6738b649b9b954c1042e7459d0a3c563f`) was written before the scans were opened; the clear words were already known from the transcription, so the count is not blind. One AI reader; no person has checked it. Every word is in `words.tsv`. Rerun: `python3 -B count_words.py`.
