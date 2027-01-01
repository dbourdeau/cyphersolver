# Clas Julius Ekeblad to Duke Karl of Södermanland, about 1767-1768: Riksarkivet K 367

Status: read in part, open avenues (751 of 831 words, 90.4%, on a strict count).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Jacob Houtrouw (TheLightningCount), with Claude (issue #3832, CC BY 4.0), from a lead of this repository's hunt of 22 December 2026 (`research/hunt_2026-12-22/paging_sweden/`). Images: Riksarkivet, A0073762 (public domain mark).

## The pieces

- `letters/`: seventeen stretches without a decipherment, on fifteen images (223 to 253), 831 words.
- `1768-07_strasbourg/`: images 268-269, held back as a test; 46 of 48 words.
- `image256_glossed/`: three lines with a decipherment of the time between them; the source of the key, not counted.

The folder holds Ekeblad's letters of 1765-1774; the cipher letters are dated by their place among the letters from France.

## The key

`key.tsv`. One sign for a letter. Eighteen letters come from the gloss of image 256; b, x, k, a second q, nn, and one sign for both f and h come from the bare stretches. Not read: a short wavy dash (four times, perhaps c), an oval with dots, a hook after M.

## Checks

- The key was frozen, then the held-back letter decoded: 47 of 48 words with one letter's allowance, 33 letter for letter (contributor's test; time stamps not verified by the review).
- `python replay.py` gives the letters printed in the issue for every line.
- The contributor counts 800 of 831 words (96.3%). The strict count leaves out 49 words that rest on a sign marked unsure: 751 of 831 (90.4%).
- The signs were not compared with the images by the review: the image server answered 503 on 25 December 2026.

## Transcription doubts

"Contributor" = the contributor's AI model on the enlarged image; no person has compared the signs with the scans.

- 49 words with a sign marked unsure (letters/words.md, last list) - read: as listed; checked: image (contributor), decode; left out of the strict count
- blotted or struck signs # (21 places) - read: not read; checked: image (contributor), decode; holes, in most of them the word is plain from the rest
- ~ (four places), OVAL, HOOK - read: not read; checked: image (contributor), decode; ~ stands where c, s or z is wanted, perhaps a form of c
- 34 and 34_, 9 and q5, x and x3 (look-alike pairs) - read: by the small mark; checked: image (contributor), decode; the writer mixes them (poirt for point, lime for mille), left as written in decryption.txt

## Remaining gaps

- 49 words on an unsure sign (`letters/words.md`) - blocker: workable (a second look at the scans).
- ~, OVAL, HOOK - blocker: too-short.
- Blotted signs and words not identified: dqberque, longeueig, #ielante, #n, peue, ax and others - blocker: illegible.

## Open avenues

- N. Erdmann, *Hemma och borta på 1700-talet* (1925) and G. Iverus, *Hertig Karl av Södermanland* 1 (1925) may print these passages. Not seen; if they do, the prior-solution entry changes.
- Duke Karl's letters to Ekeblad in the Royal Library, Stockholm: an archivist's slip in the folder says their cipher is solved there.

## Escalation

- [x] siblings: images 190-318 paged by the contributor.
- [x] clear-pages: the gloss of image 256.
- [x] known-keys: the key is in the folder itself.
- [x] print: Erdmann 1925 and Iverus 1925 found by title, not online.
- [x] key-rebuild: done.
- [x] retry: two passes and a settling pass.
