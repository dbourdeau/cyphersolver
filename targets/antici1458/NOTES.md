# antici1458: Bartolomeo Antici da Recanati to Francesco Sforza, [30 August 1458] (Milan State Archives, Carteggio Visconteo-Sforzesco cart. 1597 no. 140; DECODE R5440)

Status: read. 328 of 336 cipher words (97.6%). Method: key recovered from ciphertext-only, an independent re-solution: the text stands in print from a decipherment of the Milan chancery. Contributed by Mikael Hammarlind, with Claude, issue #5549, 30-31 December 2026, CC BY 4.0. Transcription corrected at eight places on 31 December 2026, by the contributor from the image.

## The letter

One leaf, two pages (pencil 133 and 134; 133 comes first), clear Italian and cipher mixed, 58 rows, 1,469 cipher signs. No date, no signature: it ends in clear with "Data ut in litteris" (contributor's report; these last clear words are not in the 58 rows). It was in catalogue 2405 (sign family G, eleven records).

- **Writer, addressee, date.** Bartolomeo Antici da Recanati to [Francesco Sforza], [30 August 1458]: by the edition, not from the leaf.
- **In print.** F. Senatore, *Dispacci sforzeschi da Napoli*, II (Salerno 2004), no. 36, from ASMi, Sforzesco, Potenze Estere, Napoli 1250, ff. 48-49: an undated decipherment by the Milan chancery "from a lost original in cipher". R5440 is a witness in cipher of that letter. Whether it is the lost original or a copy is not known.

**What it says.** Most barons have left the court of King Ferrante angry. They asked for too much, and he gives the offices to Catalans, above all to don Inico (Iñigo d'Avalos). The duke should write to the king in his own hand. The Count of Fondi complains that the king owes him his state and grants him nothing.

## The key

`key.tsv`, 51 signs: 37 for letters, four for words (*che, qua, que, per*), two for the king (LO, f), eight nulls. No key sheet is known. After the printed text was found, the contributor changed N (n to x, one place), f (a null to the king's name, one place) and gave LO its meaning (seven places). On 31 December he added XX, a double X with two loops, for *per* (S02, S04). The X with one loop stays *que* (S01, S05, S20, R07).

## How it was done (by the contributor)

1. Rows S01-S29 and R01-R20 were copied from the DECODE images before any key was tried.
2. A solver (simulated annealing, Italian five-letter model, clear words as context) gave the same key in 15 of 16 restarts.
3. The key was frozen, nine more rows were copied, and the key gave good Italian there too. The same reader copied both parts, so the test is not blind.
4. b / b- and pi / PI were split on the image after the text was known.
5. The printed text was found last. It settled 14 words that the first transcription did not give.
6. He then looked at these 14 places on the image and corrected eight places in the transcription (next section).

## The correction of 31 December 2026

The contributor's first image check said that no sign diverged and none was missing. That was wrong. He looked again at the 14 marked places, on the DECODE images at high magnification, and corrected eight. He knew the expected text, so this is a check and not a blind reading. The rest of the transcription was not looked at again. We did not see the images.

| place | first transcription | corrected | the key now gives |
|---|---|---|---|
| S01, start | `h- o- -\|` | `h- o-o -\|` | *ben che*, no stray b |
| S02, after the clear words | nothing | `XX` | *per lettere* |
| S02, sign 37 of the first list | `+` | `A` | *advisata* |
| S04, before `q x oo` | nothing | `6 D` | *da omne homo* |
| S04, sign 35 of the first list | `X` | `XX` | *per tucta Italia* |
| R07, sign 6 | `b` | `6` | *segniore* |
| R07, sign 22 | `BB` | `b b` | *nccdino*, for *Bucino* |
| R21, signs 7-9 | `x xl 3` | `xl 3 x` | *anche pegiore* |

## The count

336 cipher words (*l'* and *d'* as words; LO and f as one word each), counted again by script from `reading.md`. Holes: 8, the words that the key alone does not give: *el re Ferrando*, *extreme*, *regni*, *refermato*, *fratello*, *el*, *Bucino*, *Fundi*. 328 of 336 is also the contributor's number. Before the correction it was 322 of 336 (95.8%). LO counts as read: the chancery's clear text of the same letter has *soa maiesta*, *la maiesta soa* or *la maiesta del re* at all seven places. With LO as a hole it is 321 of 336 (95.5%). XX counts as read, because one sign gives *per* at both places; its value was set when the text was known. With XX as a hole the count is 326 of 336 (97.0%), and with LO and XX both as holes 319 of 336 (94.9%).

## What was checked here (an AI agent)

31 December 2026, after the correction:

- By script: the key on the corrected rows gives the word he states at each of the eight places, and nothing else in the decryption changed. `replay.py`: every departure of the reading from the key is marked.
- 1,469 signs of 51 kinds: 1,438 with a value, 23 nulls, 7 LO and one f. He gives 24 nulls, because he counts f with them.
- `python docs/_validate.py antici1458` (it-cinquecento): the key scores -2.12 a letter, the best of 200 random keys -3.76, a key fitted to shuffled signs -2.98 at best: **pass**.
- **Not checked:** the images, so the eight corrections rest on his report.

30 December 2026, on the first transcription:

- `replay.py`: key and sign list give the printed decryption in all 58 rows; every departure of the reading is marked. 1,465 signs, 1,434 with a value, 24 nulls in the issue (23 after f was moved), 7 LO: his figures.
- The SHA-256 of the 58 rows is the one he gives.
- The chancery text was read in the open data of the edition (file ar63-1-36, CC BY-NC-SA 4.0; not copied here). It is the same letter, sentence by sentence.
- `python docs/_validate.py antici1458` (it-cinquecento): the key scores -2.13 a letter, the best of 200 random keys -3.67, a key fitted to shuffled signs -2.96 at best: **pass**.
- **Not checked:** the images, which need a DECODE login. The solver was not run. The contributor reports that a second AI agent compared all 1,465 signs with the images: 1,464 agree, one is doubtful. The correction of 31 December shows that this check missed errors.

## Transcription doubts

- `XX` (S02, S04) - read: per; checked: image (by the contributor, not in the review), decode; dark and overwritten in S02, first left out as if it were struck
- `b` (S20, S22, R10) - read: c; checked: image (by the contributor, not in the review), decode; plain b on the image, without the bar that makes it f; he takes it for a slip of the writer in *refermato*, *fratello* and *Fundi*
- `b-` (S13), `ff` (S22) - read: f, g; checked: image (by the contributor, not in the review), decode; as transcribed; he takes them for slips of the writer in *regni* and *el*
- `f` (S05), `N` (S08) - read: the king's name, x; checked: image (by the contributor, not in the review), decode; as transcribed; one place each
- `q b b cl` (R07) - read: nccd; checked: image (by the contributor, not in the review), decode; the chancery text has *Bucino*
- `x` (R21, last of `xl 3 x`) - read: e; checked: image (by the contributor, not in the review), decode; overwritten

## Remaining gaps

- *Bucino*, for which the key gives *nccdino* - blocker: no-key-material; looked at again on the image by the contributor: the signs are plain, only *ino* and one *c* fit the name, and no other copy in cipher is known
- the exact words behind LO - blocker: no-key-material

## Escalation

- [x] siblings: the contributor tried the key unchanged on R5422, R5442, R5446, R5452, R5472, R5473 and R5474. It reads none of them. R5461 was not tried with it; the Gazo key does not read R5461 (his report).
- [x] clear-pages: the clear words of the leaf are part of the reading; the chancery's decipherment is in print.
- [x] known-keys: no key sheet found by the contributor.
- [x] print: Senatore 2004, no. 36.
- [x] retry: a second look at all signs by another AI agent, then a look at the 14 marked places at high magnification, which corrected eight places (contributor's reports).

## Files

`transcription.txt`, `key.tsv`, `decryption.txt`, `reading.md`, `translation_en.md`, `replay.py`, `validation.tsv`, `profile.json`.
