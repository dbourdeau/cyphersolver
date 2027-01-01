# Moscow to Berlin, SALAMBO radiogram 9416, 24 November 1920: Lezhava on German firms and the reception at the mission (catalogue 9211)

Status: in progress. Key recovered (SALAMBO key 97, width 18); decoded, not read: 16 of 39 words as received (41.0%), 22 corrected, 1 unread. Submitted by Bryce Adams with Antigravity (Gemini), issue #4810; no person has checked the reading.

[Transcription notes](transcription.md) · [ciphertext](ciphertext.txt) · [key](key.json) · [script](decode.py) · [output of the key](decryption.txt) · [words](reading.tsv) · [reading](reading.md) · [English](translation.md)

## The document

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 7, f. 911, PDF p. 71; Toruń 2896: [PDF p. 71](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=71). Moscow relay 407 W86, received at Toruń on 25 November 1920, to Kopp at Lützowufer; address number 378. The close has 97251, 24 November 1920, number 9416 and Chicherin's name; the cipher text itself ends with Lezhava's name and the number 48-647. The clear text before the cipher says that Kopp's 527 of 20 November, and another of that day without a number, cannot be deciphered.

## Key

`key.json`. Single columnar transposition, width 18, 251 letters (the last three figures of the indicator). Sending slot of each column, from 0: `8 3 9 12 10 2 4 11 5 14 6 13 0 15 1 16 17 7`. `python decode.py` writes `decryption.txt` and recounts `reading.tsv`. The order is in no key file of the Soviet folders of the repository (review, 28 Dec 2026).

## How it was found, and controls

Contributor: a sweep of widths 12-28 on the copy made without the key; width 18 stood out (+0.199 a letter; 17: -0.102, 19: -0.039); 0 of 10,000 random orders, 0 of 10,000 shuffles, 0 of 153 swaps and 0 of 306 inserts as high. The solver and its table are not public; not repeated by the review. Review: own script gives the posted output letter for letter. Then the whole sheet was compared with the scan and 14 letters were changed to what stands there. The change was made for the ink, and the text became clearer by it: *akselqroda*, *vosemq* and *shestq* are whole now and *tchk* (stop) stands twice. This is a small independent sign that the key is right.

## Reading

Akselrod reports that representatives of German firms come to him and say that they cannot get a hearing at Kopp's office; Kopp does not answer Akselrod's inquiries; passed on for information, no. 48-647, Lezhava. The contributor takes Akselrod for Tobias Akselrod; not checked.

Counting rule as in kopp1920no745: a word counts only when every letter stands in the transcription.

## Remaining gaps

- Corrected words - blocker: workable. Mostly one letter each; o/a and g/q are not distinct in this hand.
- oenah, before "vy ne otvechaete" - blocker: workable. Five letters unread.
- 6 lost letters - blocker: illegible. No second copy known.

## Escalation

- [x] siblings: no other telegram with a 97 indicator is known here.
- [x] clear-pages: the clear preamble and the close were read.
- [x] known-keys: compared with the key files of the Soviet folders; no match.
- [x] retry: whole sheet compared with the scan in the review.
- [ ] print: *Dokumenty vneshnei politiki SSSR* III and the Soviet-German collections not searched for this text.

## Credit

Bryce Adams with Antigravity (Gemini): transcription, key 97, reading and translation (issue #4810, CC BY 4.0). Daniel Bourdeau: catalogue 9211. The scans belong to the archive and are not licensed with this folder.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Lezhava to Kopp, Berlin, 24 November 1920](https://www.ww1ciphers.com/m/2769) (his count: 50 of 50 (deciphered)). 32% of his words stand without brackets; our key on our transcription gives 12% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
