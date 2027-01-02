# Four cipher messages of the Orgesch in Baden, May and June 1921 (catalogue 13082)

Status: read in part. 76 of 93 cipher words come straight from the key (81.7%). Every open letter is a typing slip or was left out on the only sheet.

## Documents

Generallandesarchiv Karlsruhe, 309 Nr. 6146, images 8 to 11: four typed messages to Philipp Klar in Heidelberg, a cover address (contributor). [Archive link](http://www.landesarchiv-bw.de/plink/?f=4-1105361). The scan was not compared in the review (the archive’s site is not open to automatic access).

| message | image | date | letters | words exact |
|---|---|---|---|---|
| Chi. 196 | 8 | 1 June 1921 | 196 | 24 of 27 |
| Chi: 258 | 9 | 25 May 1921 | 258 | 31 of 33 |
| Chi: 105 | 10 | 31 May 1921 | 95 | 7 of 17 |
| Chi 114 | 11 | 2 June 1921 | 114 | 14 of 16 |

A fifth message, Chi. 278 of 7 June (image 70), was deciphered in 1921 on image 71. It is not counted here.

## Key

Columnar transposition, 17 columns, key sentence **DER MAI IST GEKOMMEN**. Equal letters are numbered from left to right: 2 3 15 10 1 7 8 16 17 6 4 9 14 11 12 5 13. The key sentence stands in pencil at the foot of image 10 and over the grid of image 71 (contributor). This project noted it on 21 December 2026 and opened the messages with it, without keeping a text (`research/hunt_2026-12-21/germany/held.json`).

## Reading

- Chi. 196: *verfügbsr*, *uhterwegs* and *fragezeicnen* are typing slips.
- Chi. 258: *sbstimmungspolizei* and *kommem*. Two slips in 33 words, so the message counts as read by the floor for short texts.
- Chi. 114: *lei* for *bei* and *zeitungsartikrl*. Read by the same floor.
- Chi. 105: the heading says 105 letters, 95 are typed. Two groups are missing after letter 50. With ten empty places there, the rest falls into words, each with at most one empty place. `decode.py` shows them as dots. Chi. 196 of the next day says that message 105 could not be read.

`python decode.py` writes `decryption.txt` and counts the words.

## Remaining gaps

- Chi. 105: nine words with one letter missing - blocker: no-key-material; two groups of five letters were left out on the only sheet; the receiver also could not read it (Chi. 196)
- typing slips in the four messages - blocker: open-codes; single wrong or exchanged letters; the words are not in doubt

## Escalation

- [x] siblings - the fifth message has a decipherment of 1921 and the same key
- [x] clear-pages - all 230 images seen by the contributor, no other decipherment
- [x] known-keys - the key stands in the file; three other key sentences noted there are not needed
- [x] print - no print of the messages found
- [x] key-rebuild - not needed
- [x] retry - the missing groups of Chi. 105 were placed by the length in the heading

## Credit

Vincent Johansson, with Google Gemini (issue #4774, MIT licence): transcription, texts, translation. This project: find of the messages and of the key in the file. No person has checked the reading. The scans are not licensed with this folder.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Orgesch to Heidelberg, Chi: 105, 31 May 1921](https://www.ww1ciphers.com/m/15755). 41% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: no higher state by our count.
