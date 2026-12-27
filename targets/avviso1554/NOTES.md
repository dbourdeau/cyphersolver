# Avviso on Venice, Ferrara, Mantua and Siena, December 1554 (ASF, Mediceo del Principato 436, c. 900r; catalogue 2344)

Status: read from an existing decipherment (76 of 80 cipher words sure with the finished key, 95.0%). Key state: known for all 47 different groups of this sheet. The review could not compare the figures with the image.

Contributed by Yassin En Naimi (GitHub yakinopilsindaco) with Claude, issue #3093, 22 December 2026.

Files: [transcription](transcription.txt) · [key](key.tsv) · [script](decode.py) · [output](decryption.txt) · [clear copy, c. 897r](clear_copy_897r.txt) · [reading](reading.md) · [translation](translation.md)

## Document

Archivio di Stato di Firenze (ASF), Mediceo del Principato (MdP) 436, c. 900r: an unsigned and undated report to Cosimo I, filed among letters of late December 1554. Six lines of figures, then four lines in clear on "Il Rollo" and the French ambassador in Switzerland. [Image](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/436/1810_C_900_R.ptif/full/2000,/0/default.jpg). The verso has no writing of its own; the contributor used its mirrored image for figures hidden by a fold.

**C. 897r of the same volume is a complete clear copy of the ciphered passage**, with a few words struck out and replaced. [Image](https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/436/1804_C_897_R.ptif/full/2000,/0/default.jpg). It does not have the clear lines on Rollo. The inventory (vol. VII, pp. 217-218) lists both leaves and does not connect them.

## How the key was found

1. From the figures alone. Figures with a dot are vowels, and the groups beginning with 8 are consonants. A computer search gave readable Italian. The contributor reports 23 of 24 letter groups (220 of 222 places) from a second solver that was not given the key, and much lower scores for the same groups in shuffled order. That solver is not in this folder, so the review did not repeat it.
2. Then the contributor recognised c. 897r as the clear text. It gave the names and word groups and corrected five values (7.1, 7.2, 7.3, 91, 93). The first key gives 234 of the 258 groups as c. 897r has them (contributor's count).

Because the full clear text exists in the archive, the method is "read from existing decipherment". The step from the ciphertext alone came first and covered the letters.

## Key

Each vowel has two signs (a 0. and 19; e 2. and 15; i 3. and 10; o 4. and 83; u 5. and 89), each consonant one. x. = dot above. Two-figure consonants run in alphabetical order: 12-17 b to g, 80-88 l to t. Words: see `key.tsv`.

Four signs are written irregularly, once each: 1 with a dot (u), 4 and 3 without their dots (o, i), and the last figure of L3 (a), seen only through the verso.

## Count

80 words in cipher (a code for a person or title counts as one). Four are holes:

- *mossa*: the figures give only *mos*
- *sono*: the figures give *nono*; the first figure pair is heavily inked
- *seguindo*: 17 and 1. are uncertain signs, read with the help of c. 897r
- *mancha*: no dot is seen on the last figure

76 of 80 are sure, 95.0%. *Lo* and *di* in L5 are counted: only the dot is missing on 4 and 3, and c. 897r has these words. Without them it would be 74 of 80 (92.5%).

## Transcription doubts

All from the contributor; the review had no image.

- L1 13 11 15 (che) - read: as given; checked: image (by the contributor's agents only), decode; a second transcription has one stroke fewer
- L2 last group, 17 - read: 17; checked: image (by the contributor's agents only), decode; a fold hides part of it, and the first figure could be 8 on the recto
- L3 1. 3. - read: two groups (u, i); checked: image (by the contributor's agents only), decode; first taken as one group, split after reading c. 897r
- L3 last figure - read: 0 without a dot; checked: image (by the contributor's agents only), decode; seen only through the verso
- L4 81 in *metere* - read: 81; checked: image (by the contributor's agents only), decode; a second transcription has 11
- L5 88 3. (ti) - read: as given; checked: image (by the contributor's agents only), decode; a second transcription has a dotted 5
- L5 82 4. (no) - read: 82; checked: image (by the contributor's agents only), decode; may be 87 (*so*, as in c. 897r)

## Context

By the contributor, not checked by the review: Siena was under siege in December 1554. Ferrante Gonzaga, governor of Milan, had been called to the imperial court early in 1554, which fits the report that Mantua wants the emperor to send him back. "Rollo" is probably Walter Roll of Uri. The writer is not named.

## Prior art

- The archive: c. 897r (above).
- No publication of the cipher, the key or the link between the two leaves was found by the contributor. Catalogue vetting of 6 November 2026: nothing in the inventory. HCPortal register, local copy: nothing (27 December 2026). DECODE key tables of ASF, SI vol. 3, were not compared; Tomokiyo and Lasry were not searched one by one.

## Remaining gaps

- *mossa*, *sono* - blocker: too-short; the writer's figures do not give the word, c. 897r does
- *seguindo*, *mancha* - blocker: illegible; fold and blot, by the contributor's description

## Escalation

- [x] siblings: vinta1554 (June 1554, DECODE R6089) uses another key: 80 is l here and e there, 91 *francesi* and i; neighbouring leaves are clear letters, apart from c. 897r
- [x] clear-pages: c. 897r is the clear copy
- [ ] known-keys: DECODE tables of ASFi_SIVol3 not compared
- [x] print: nothing found
- [x] key-rebuild: complete for this sheet
- [ ] retry: compare c. 900r and c. 897r with the images when the server answers

## Provenance and licence

Transcription, key, reading and translation: Yassin En Naimi, with Claude, issue #3093, CC BY 4.0. The archive's images are not covered; none is stored here. Folder, count and script: review with Claude. No person among the maintainers has checked the reading.
